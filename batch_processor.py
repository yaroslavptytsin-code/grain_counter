"""
Batch Processor for Grain Counter
Copyright (c) 2025 Grain Counter Research Application. All rights reserved.

Process multiple images and export results to CSV
"""

import os
import sys
import argparse
from pathlib import Path
import pandas as pd
from datetime import datetime
import cv2
from grain_counter import GrainCounter


class BatchProcessor:
    """Process multiple grain images in batch mode."""
    
    def __init__(self, config_file=None):
        """
        Initialize batch processor.
        
        Args:
            config_file: Optional path to configuration JSON file
        """
        self.counter = GrainCounter()
        if config_file:
            self.counter.load_config(config_file)
        
        self.results = []
        
    def process_directory(self, input_dir, output_dir=None, save_images=True):
        """
        Process all images in a directory.
        
        Args:
            input_dir: Directory containing input images
            output_dir: Directory to save results (default: input_dir/results)
            save_images: Whether to save annotated images
        """
        input_path = Path(input_dir)
        
        if not input_path.exists():
            raise ValueError(f"Input directory does not exist: {input_dir}")
        
        # Setup output directory
        if output_dir is None:
            output_dir = input_path / 'results'
        else:
            output_dir = Path(output_dir)
        
        if save_images:
            output_dir.mkdir(parents=True, exist_ok=True)
        
        # Supported image formats
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'}
        
        # Find all image files
        image_files = [
            f for f in input_path.iterdir() 
            if f.is_file() and f.suffix.lower() in image_extensions
        ]
        
        if not image_files:
            print(f"No image files found in {input_dir}")
            return
        
        print(f"\nProcessing {len(image_files)} images...")
        print("=" * 70)
        
        # Process each image
        for i, image_file in enumerate(image_files, 1):
            try:
                print(f"[{i}/{len(image_files)}] Processing: {image_file.name}")
                
                # Count grains
                count, output, stats = self.counter.count_grains(str(image_file))
                
                # Store results
                result = {
                    'filename': image_file.name,
                    'count': count,
                    'avg_area_px': round(stats['average_area'], 2),
                    'total_area_px': round(stats['total_area'], 2),
                    'min_area_px': round(stats['min_area'], 2),
                    'max_area_px': round(stats['max_area'], 2),
                    'std_area_px': round(stats['std_area'], 2),
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                self.results.append(result)
                
                print(f"  [OK] Count: {count} grains")
                
                # Save annotated image
                if save_images:
                    output_path = output_dir / f"{image_file.stem}_counted{image_file.suffix}"
                    cv2.imwrite(str(output_path), output)
                
            except Exception as e:
                    print(f"  [ERROR] Error: {str(e)}")
                self.results.append({
                    'filename': image_file.name,
                    'count': -1,
                    'avg_area_px': 0,
                    'total_area_px': 0,
                    'min_area_px': 0,
                    'max_area_px': 0,
                    'std_area_px': 0,
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'error': str(e)
                })
        
        print("=" * 70)
        print(f"[OK] Completed processing {len(image_files)} images\n")
        
    def export_results(self, output_file):
        """
        Export results to CSV file.
        
        Args:
            output_file: Path to output CSV file
        """
        if not self.results:
            print("No results to export")
            return
        
        df = pd.DataFrame(self.results)
        df.to_csv(output_file, index=False)
        print(f"Results exported to: {output_file}")
        
    def print_summary(self):
        """Print summary statistics."""
        if not self.results:
            print("No results available")
            return
        
        df = pd.DataFrame(self.results)
        
        # Filter out errors
        valid_results = df[df['count'] >= 0]
        
        if valid_results.empty:
            print("All images failed to process")
            return
        
        print("\n" + "=" * 70)
        print("BATCH PROCESSING SUMMARY")
        print("=" * 70)
        print(f"Total images processed: {len(df)}")
        print(f"Successfully processed: {len(valid_results)}")
        print(f"Failed: {len(df) - len(valid_results)}")
        print()
        print("Grain Count Statistics:")
        print(f"  Total grains counted: {valid_results['count'].sum()}")
        print(f"  Average per image: {valid_results['count'].mean():.1f}")
        print(f"  Min: {valid_results['count'].min()}")
        print(f"  Max: {valid_results['count'].max()}")
        print(f"  Std Dev: {valid_results['count'].std():.2f}")
        print()
        print("Grain Size Statistics (pixels):")
        print(f"  Average grain area: {valid_results['avg_area_px'].mean():.2f}")
        print(f"  Range: {valid_results['avg_area_px'].min():.2f} - {valid_results['avg_area_px'].max():.2f}")
        print("=" * 70 + "\n")


def main():
    """Main entry point for batch processor."""
    parser = argparse.ArgumentParser(
        description='Batch process grain images',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python batch_processor.py samples/
  python batch_processor.py samples/ --config rice_config.json
  python batch_processor.py samples/ --output results/ --no-save-images
        """
    )
    
    parser.add_argument(
        'input_dir',
        help='Directory containing input images'
    )
    
    parser.add_argument(
        '--output', '-o',
        help='Output directory for results (default: input_dir/results)',
        default=None
    )
    
    parser.add_argument(
        '--config', '-c',
        help='Configuration file (JSON)',
        default=None
    )
    
    parser.add_argument(
        '--csv',
        help='Output CSV file (default: input_dir/results.csv)',
        default=None
    )
    
    parser.add_argument(
        '--no-save-images',
        action='store_true',
        help='Do not save annotated images (only export CSV)'
    )
    
    args = parser.parse_args()
    
    # Initialize processor
    try:
        processor = BatchProcessor(args.config)
    except Exception as e:
        print(f"Error loading configuration: {e}")
        sys.exit(1)
    
    # Process directory
    try:
        processor.process_directory(
            args.input_dir,
            args.output,
            save_images=not args.no_save_images
        )
    except Exception as e:
        print(f"Error during processing: {e}")
        sys.exit(1)
    
    # Print summary
    processor.print_summary()
    
    # Export CSV
    csv_file = args.csv
    if csv_file is None:
        input_path = Path(args.input_dir)
        csv_file = input_path / 'results.csv'
    
    try:
        processor.export_results(csv_file)
    except Exception as e:
        print(f"Error exporting results: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

