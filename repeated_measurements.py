"""
Repeated Measurements Tool for Grain Counter
Copyright (c) 2025 Grain Counter Research Application. All rights reserved.

Supports measuring the same sample 3-5 times and calculating average values
Following proper scientific measurement protocols
"""

import cv2
import numpy as np
from grain_counter import GrainCounter
from datetime import datetime
import pandas as pd
import json
import os
from typing import List, Dict


class RepeatedMeasurements:
    """
    Tool for conducting repeated measurements and calculating averages.
    Follows scientific methodology for reliable grain counting.
    """
    
    def __init__(self, sample_name: str = "Sample", num_measurements: int = 3):
        """
        Initialize repeated measurements session.
        
        Args:
            sample_name: Name/ID of the sample being measured
            num_measurements: Number of measurements to perform (3-5 recommended)
        """
        self.sample_name = sample_name
        self.num_measurements = num_measurements
        self.measurements = []
        self.counter = GrainCounter()
        self.session_id = datetime.now().strftime('%Y%m%d_%H%M%S')
        
    def add_measurement(self, image_path: str, measurement_num: int = None) -> Dict:
        """
        Add a measurement from an image.
        
        Args:
            image_path: Path to the image file
            measurement_num: Optional measurement number
            
        Returns:
            Dictionary containing measurement results
        """
        if measurement_num is None:
            measurement_num = len(self.measurements) + 1
        
        print(f"\nProcessing Measurement #{measurement_num}...")
        
        # Count grains
        count, output, stats = self.counter.count_grains(image_path)
        
        # Record measurement
        measurement = {
            'measurement_num': measurement_num,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'image_path': image_path,
            'count': count,
            'avg_area': stats['average_area'],
            'total_area': stats['total_area'],
            'min_area': stats['min_area'],
            'max_area': stats['max_area'],
            'std_area': stats['std_area'],
            'background': stats['background_detected'],
        }
        
        self.measurements.append(measurement)
        
        print(f"  [OK] Count: {count} grains")
        print(f"  [OK] Background: {stats['background_detected']}")
        
        return measurement
    
    def calculate_statistics(self) -> Dict:
        """
        Calculate average values and statistical measures across all measurements.
        
        Returns:
            Dictionary containing average values and statistics
        """
        if not self.measurements:
            raise ValueError("No measurements recorded yet")
        
        counts = [m['count'] for m in self.measurements]
        avg_areas = [m['avg_area'] for m in self.measurements]
        
        stats = {
            # Count statistics
            'mean_count': np.mean(counts),
            'std_count': np.std(counts, ddof=1) if len(counts) > 1 else 0,
            'min_count': min(counts),
            'max_count': max(counts),
            'median_count': np.median(counts),
            'cv_count': (np.std(counts, ddof=1) / np.mean(counts) * 100) if len(counts) > 1 and np.mean(counts) > 0 else 0,
            
            # Area statistics
            'mean_avg_area': np.mean(avg_areas),
            'std_avg_area': np.std(avg_areas, ddof=1) if len(avg_areas) > 1 else 0,
            
            # Measurement info
            'num_measurements': len(self.measurements),
            'sample_name': self.sample_name,
            'session_id': self.session_id,
        }
        
        return stats
    
    def print_summary(self):
        """Print a formatted summary of all measurements and averages."""
        if not self.measurements:
            print("No measurements recorded yet")
            return
        
        stats = self.calculate_statistics()
        
        print("\n" + "="*70)
        print(f"REPEATED MEASUREMENTS SUMMARY")
        print("="*70)
        print(f"Sample: {self.sample_name}")
        print(f"Session ID: {self.session_id}")
        print(f"Number of measurements: {stats['num_measurements']}")
        print("\n" + "-"*70)
        print("Individual Measurements:")
        print("-"*70)
        
        for m in self.measurements:
            print(f"Measurement #{m['measurement_num']}: {m['count']} grains " +
                  f"(Avg Area: {m['avg_area']:.2f} px²)")
        
        print("\n" + "-"*70)
        print("STATISTICAL ANALYSIS:")
        print("-"*70)
        print(f"Mean Count:        {stats['mean_count']:.2f} grains")
        print(f"Standard Deviation: {stats['std_count']:.2f} grains")
        print(f"Coefficient of Variation: {stats['cv_count']:.2f}%")
        print(f"Range:             {stats['min_count']} - {stats['max_count']} grains")
        print(f"Median Count:      {stats['median_count']:.1f} grains")
        print("\n" + "-"*70)
        print("Average Grain Size:")
        print("-"*70)
        print(f"Mean Area:         {stats['mean_avg_area']:.2f} pixels²")
        print(f"Std Dev:           {stats['std_avg_area']:.2f} pixels²")
        print("="*70)
        
        # Quality assessment
        if stats['cv_count'] < 5:
            quality = "EXCELLENT"
        elif stats['cv_count'] < 10:
            quality = "GOOD"
        elif stats['cv_count'] < 15:
            quality = "ACCEPTABLE"
        else:
            quality = "POOR - Consider more careful sample preparation"
        
        print(f"\nMeasurement Quality: {quality}")
        print(f"(CV = {stats['cv_count']:.2f}%, Lower is better)")
        print("="*70 + "\n")
    
    def export_to_csv(self, output_path: str = None):
        """
        Export measurements and statistics to CSV file.
        
        Args:
            output_path: Path to save CSV file (auto-generated if None)
        """
        if not self.measurements:
            print("No measurements to export")
            return
        
        if output_path is None:
            output_path = f"measurements_{self.sample_name}_{self.session_id}.csv"
        
        # Create DataFrame with measurements
        df_measurements = pd.DataFrame(self.measurements)
        
        # Calculate statistics
        stats = self.calculate_statistics()
        
        # Create summary row
        summary_data = {
            'measurement_num': 'AVERAGE',
            'timestamp': '',
            'image_path': '',
            'count': stats['mean_count'],
            'avg_area': stats['mean_avg_area'],
            'total_area': '',
            'min_area': '',
            'max_area': '',
            'std_area': '',
            'background': '',
        }
        
        std_data = {
            'measurement_num': 'STD DEV',
            'timestamp': '',
            'image_path': '',
            'count': stats['std_count'],
            'avg_area': stats['std_avg_area'],
            'total_area': '',
            'min_area': '',
            'max_area': '',
            'std_area': '',
            'background': '',
        }
        
        cv_data = {
            'measurement_num': 'CV (%)',
            'timestamp': '',
            'image_path': '',
            'count': stats['cv_count'],
            'avg_area': '',
            'total_area': '',
            'min_area': '',
            'max_area': '',
            'std_area': '',
            'background': '',
        }
        
        # Append summary rows
        df_summary = pd.DataFrame([summary_data, std_data, cv_data])
        df_final = pd.concat([df_measurements, df_summary], ignore_index=True)
        
        # Export to CSV
        df_final.to_csv(output_path, index=False)
        print(f"[OK] Results exported to: {output_path}")
        
    def export_to_json(self, output_path: str = None):
        """Export full measurement data to JSON file."""
        if not self.measurements:
            print("No measurements to export")
            return
        
        if output_path is None:
            output_path = f"measurements_{self.sample_name}_{self.session_id}.json"
        
        data = {
            'sample_name': self.sample_name,
            'session_id': self.session_id,
            'measurements': self.measurements,
            'statistics': self.calculate_statistics(),
        }
        
        with open(output_path, 'w') as f:
            json.dump(data, f, indent=4)
        
        print(f"[OK] Detailed results exported to: {output_path}")


def interactive_measurement_session():
    """Run an interactive measurement session."""
    print("\n" + "="*70)
    print("REPEATED MEASUREMENTS - Interactive Session")
    print("="*70)
    
    # Get sample information
    sample_name = input("\nEnter sample name/ID: ").strip()
    if not sample_name:
        sample_name = "Sample"
    
    while True:
        try:
            num_measurements = int(input("Number of measurements (3-5 recommended): "))
            if 1 <= num_measurements <= 10:
                break
            else:
                print("Please enter a number between 1 and 10")
        except ValueError:
            print("Please enter a valid number")
    
    # Create session
    session = RepeatedMeasurements(sample_name, num_measurements)
    
    print(f"\n[OK] Session created: {session.session_id}")
    print(f"  Sample: {sample_name}")
    print(f"  Measurements: {num_measurements}")
    
    # Collect measurements
    for i in range(1, num_measurements + 1):
        print(f"\n--- Measurement {i}/{num_measurements} ---")
        
        while True:
            image_path = input(f"Enter path to image #{i} (or 'skip' to skip): ").strip()
            
            if image_path.lower() == 'skip':
                print("  Skipped")
                break
            
            if not os.path.exists(image_path):
                print(f"  Error: File not found: {image_path}")
                continue
            
            try:
                session.add_measurement(image_path, i)
                break
            except Exception as e:
                print(f"  Error processing image: {str(e)}")
                retry = input("  Try another image? (y/n): ").strip().lower()
                if retry != 'y':
                    break
    
    # Display results
    if session.measurements:
        session.print_summary()
        
        # Export options
        export = input("\nExport results? (y/n): ").strip().lower()
        if export == 'y':
            session.export_to_csv()
            session.export_to_json()
    else:
        print("\nNo measurements were recorded.")


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Repeated measurements for grain counting',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python repeated_measurements.py
  
  # Specify images directly
  python repeated_measurements.py sample1.jpg sample2.jpg sample3.jpg --name "Rice_Batch_A"
        """
    )
    
    parser.add_argument(
        'images',
        nargs='*',
        help='Image files to process'
    )
    
    parser.add_argument(
        '--name', '-n',
        default='Sample',
        help='Sample name/ID'
    )
    
    parser.add_argument(
        '--export-csv',
        help='Export to CSV file'
    )
    
    parser.add_argument(
        '--export-json',
        help='Export to JSON file'
    )
    
    args = parser.parse_args()
    
    if not args.images:
        # Run interactive mode
        interactive_measurement_session()
    else:
        # Process specified images
        session = RepeatedMeasurements(args.name, len(args.images))
        
        for i, image_path in enumerate(args.images, 1):
            if os.path.exists(image_path):
                try:
                    session.add_measurement(image_path, i)
                except Exception as e:
                    print(f"Error processing {image_path}: {str(e)}")
            else:
                print(f"Warning: File not found: {image_path}")
        
        # Display and export results
        if session.measurements:
            session.print_summary()
            
            if args.export_csv:
                session.export_to_csv(args.export_csv)
            else:
                session.export_to_csv()
            
            if args.export_json:
                session.export_to_json(args.export_json)


if __name__ == "__main__":
    main()

