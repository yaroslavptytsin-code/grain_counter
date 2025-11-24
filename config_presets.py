"""
Configuration Presets for Different Grain Types
Copyright (c) 2025 Grain Counter Research Application. All rights reserved.

Pre-tuned parameters for optimal counting of various grain types
"""

import json
import os

# Preset configurations for different grain types
PRESETS = {
    'rice_long': {
        'description': 'Long grain rice (e.g., Basmati, Jasmine)',
        'config': {
            'blur_kernel': (7, 7),
            'morph_kernel': (3, 3),
            'morph_iterations': 2,
            'dilation_iterations': 3,
            'distance_threshold': 0.6,
            'min_grain_area': 30,
            'max_grain_area': 200,
        }
    },
    'rice_short': {
        'description': 'Short grain rice (e.g., Sushi rice, Arborio)',
        'config': {
            'blur_kernel': (7, 7),
            'morph_kernel': (3, 3),
            'morph_iterations': 2,
            'dilation_iterations': 3,
            'distance_threshold': 0.7,
            'min_grain_area': 40,
            'max_grain_area': 250,
        }
    },
    'wheat': {
        'description': 'Wheat kernels',
        'config': {
            'blur_kernel': (7, 7),
            'morph_kernel': (3, 3),
            'morph_iterations': 2,
            'dilation_iterations': 3,
            'distance_threshold': 0.7,
            'min_grain_area': 20,
            'max_grain_area': 150,
        }
    },
    'corn': {
        'description': 'Corn kernels',
        'config': {
            'blur_kernel': (9, 9),
            'morph_kernel': (3, 3),
            'morph_iterations': 2,
            'dilation_iterations': 4,
            'distance_threshold': 0.65,
            'min_grain_area': 100,
            'max_grain_area': 800,
        }
    },
    'beans_small': {
        'description': 'Small beans (e.g., Black beans, Navy beans)',
        'config': {
            'blur_kernel': (7, 7),
            'morph_kernel': (3, 3),
            'morph_iterations': 2,
            'dilation_iterations': 3,
            'distance_threshold': 0.7,
            'min_grain_area': 80,
            'max_grain_area': 500,
        }
    },
    'beans_large': {
        'description': 'Large beans (e.g., Lima beans, Kidney beans)',
        'config': {
            'blur_kernel': (9, 9),
            'morph_kernel': (3, 3),
            'morph_iterations': 2,
            'dilation_iterations': 4,
            'distance_threshold': 0.65,
            'min_grain_area': 150,
            'max_grain_area': 1000,
        }
    },
    'quinoa': {
        'description': 'Quinoa seeds',
        'config': {
            'blur_kernel': (5, 5),
            'morph_kernel': (3, 3),
            'morph_iterations': 3,
            'dilation_iterations': 2,
            'distance_threshold': 0.8,
            'min_grain_area': 5,
            'max_grain_area': 40,
        }
    },
    'sesame': {
        'description': 'Sesame seeds',
        'config': {
            'blur_kernel': (5, 5),
            'morph_kernel': (3, 3),
            'morph_iterations': 3,
            'dilation_iterations': 2,
            'distance_threshold': 0.8,
            'min_grain_area': 3,
            'max_grain_area': 30,
        }
    },
    'barley': {
        'description': 'Barley grains',
        'config': {
            'blur_kernel': (7, 7),
            'morph_kernel': (3, 3),
            'morph_iterations': 2,
            'dilation_iterations': 3,
            'distance_threshold': 0.7,
            'min_grain_area': 35,
            'max_grain_area': 220,
        }
    },
    'oats': {
        'description': 'Oat grains',
        'config': {
            'blur_kernel': (7, 7),
            'morph_kernel': (3, 3),
            'morph_iterations': 2,
            'dilation_iterations': 3,
            'distance_threshold': 0.65,
            'min_grain_area': 50,
            'max_grain_area': 300,
        }
    },
    'lentils': {
        'description': 'Lentil seeds',
        'config': {
            'blur_kernel': (7, 7),
            'morph_kernel': (3, 3),
            'morph_iterations': 2,
            'dilation_iterations': 3,
            'distance_threshold': 0.75,
            'min_grain_area': 25,
            'max_grain_area': 180,
        }
    },
}


def save_preset(preset_name, output_dir='configs'):
    """
    Save a preset configuration to a JSON file.
    
    Args:
        preset_name: Name of the preset from PRESETS dictionary
        output_dir: Directory to save the configuration file
    """
    if preset_name not in PRESETS:
        raise ValueError(f"Unknown preset: {preset_name}")
    
    os.makedirs(output_dir, exist_ok=True)
    
    preset = PRESETS[preset_name]
    filename = f"{preset_name}_config.json"
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w') as f:
        json.dump(preset['config'], f, indent=4)
    
    print(f"Saved {preset['description']} configuration to: {filepath}")


def save_all_presets(output_dir='configs'):
    """
    Save all preset configurations to JSON files.
    
    Args:
        output_dir: Directory to save the configuration files
    """
    print(f"Saving all presets to {output_dir}/")
    print("=" * 60)
    
    for preset_name in PRESETS:
        save_preset(preset_name, output_dir)
    
    print("=" * 60)
    print(f"[OK] Saved {len(PRESETS)} preset configurations")


def list_presets():
    """List all available presets with descriptions."""
    print("\nAvailable Grain Type Presets:")
    print("=" * 70)
    
    for name, preset in PRESETS.items():
        print(f"\n{name}:")
        print(f"  Description: {preset['description']}")
        print(f"  Parameters:")
        for key, value in preset['config'].items():
            print(f"    - {key}: {value}")
    
    print("\n" + "=" * 70)


def create_custom_preset(
    name,
    description,
    blur_kernel=(7, 7),
    morph_kernel=(3, 3),
    morph_iterations=2,
    dilation_iterations=3,
    distance_threshold=0.7,
    min_grain_area=20,
    max_grain_area=5000
):
    """
    Create a custom preset configuration.
    
    Args:
        name: Name for the custom preset
        description: Description of the grain type
        blur_kernel: Gaussian blur kernel size
        morph_kernel: Morphological operation kernel size
        morph_iterations: Number of morphological iterations
        dilation_iterations: Number of dilation iterations
        distance_threshold: Distance transform threshold (0.0-1.0)
        min_grain_area: Minimum grain area in pixels
        max_grain_area: Maximum grain area in pixels
    
    Returns:
        Dictionary containing the custom configuration
    """
    return {
        'description': description,
        'config': {
            'blur_kernel': blur_kernel,
            'morph_kernel': morph_kernel,
            'morph_iterations': morph_iterations,
            'dilation_iterations': dilation_iterations,
            'distance_threshold': distance_threshold,
            'min_grain_area': min_grain_area,
            'max_grain_area': max_grain_area,
        }
    }


def main():
    """Main entry point for preset configuration management."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Manage grain counter configuration presets'
    )
    
    parser.add_argument(
        '--list', '-l',
        action='store_true',
        help='List all available presets'
    )
    
    parser.add_argument(
        '--save-all',
        action='store_true',
        help='Save all presets to JSON files'
    )
    
    parser.add_argument(
        '--save',
        metavar='PRESET',
        help='Save a specific preset to JSON file'
    )
    
    parser.add_argument(
        '--output', '-o',
        default='configs',
        help='Output directory for configuration files (default: configs)'
    )
    
    args = parser.parse_args()
    
    if args.list:
        list_presets()
    elif args.save_all:
        save_all_presets(args.output)
    elif args.save:
        try:
            save_preset(args.save, args.output)
        except ValueError as e:
            print(f"Error: {e}")
            print("\nUse --list to see available presets")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

