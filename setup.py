"""
Setup script for Grain Counter application
Handles initial setup and environment configuration
"""

import os
import sys
import subprocess


def check_python_version():
    """Check if Python version is 3.8 or higher."""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✓ Python version: {sys.version.split()[0]}")
    return True


def create_directories():
    """Create necessary directories for the project."""
    directories = [
        'samples',
        'configs',
        'results',
    ]
    
    print("\nCreating project directories...")
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"  ✓ {directory}/")
    
    return True


def install_dependencies():
    """Install required Python packages."""
    print("\nInstalling dependencies...")
    
    try:
        # Check if pip is available
        subprocess.run([sys.executable, '-m', 'pip', '--version'], 
                      check=True, capture_output=True)
        
        # Install requirements
        print("  Installing packages from requirements.txt...")
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("  ✓ All dependencies installed successfully")
            return True
        else:
            print(f"  ❌ Error installing dependencies:")
            print(f"     {result.stderr}")
            return False
            
    except subprocess.CalledProcessError:
        print("  ❌ pip is not available")
        return False
    except Exception as e:
        print(f"  ❌ Error: {str(e)}")
        return False


def create_sample_images():
    """Create sample test images."""
    print("\nCreating sample images...")
    
    try:
        import numpy as np
        import cv2
        
        samples_dir = 'samples'
        
        # Sample 1: Few grains
        img1 = np.zeros((400, 600, 3), dtype=np.uint8)
        positions = [(150, 200), (300, 200), (450, 200)]
        for pos in positions:
            cv2.circle(img1, pos, 35, (255, 255, 255), -1)
        cv2.imwrite(os.path.join(samples_dir, 'sample_few_grains.jpg'), img1)
        print("  ✓ sample_few_grains.jpg")
        
        # Sample 2: Many grains
        img2 = np.zeros((500, 500, 3), dtype=np.uint8)
        for i in range(5):
            for j in range(5):
                x = 60 + i * 90
                y = 60 + j * 90
                cv2.circle(img2, (x, y), 30, (255, 255, 255), -1)
        cv2.imwrite(os.path.join(samples_dir, 'sample_grid_grains.jpg'), img2)
        print("  ✓ sample_grid_grains.jpg")
        
        # Sample 3: Touching grains
        img3 = np.zeros((400, 400, 3), dtype=np.uint8)
        cv2.circle(img3, (150, 200), 40, (255, 255, 255), -1)
        cv2.circle(img3, (210, 200), 40, (255, 255, 255), -1)
        cv2.circle(img3, (180, 160), 35, (255, 255, 255), -1)
        cv2.imwrite(os.path.join(samples_dir, 'sample_touching_grains.jpg'), img3)
        print("  ✓ sample_touching_grains.jpg")
        
        return True
        
    except ImportError:
        print("  ⚠ OpenCV not yet installed, skipping sample creation")
        print("    Run 'python test_grain_counter.py --create-samples' later")
        return True
    except Exception as e:
        print(f"  ❌ Error creating samples: {str(e)}")
        return False


def generate_config_presets():
    """Generate configuration presets."""
    print("\nGenerating configuration presets...")
    
    try:
        from config_presets import save_all_presets
        save_all_presets('configs')
        return True
    except ImportError:
        print("  ⚠ Dependencies not yet installed, skipping preset generation")
        print("    Run 'python config_presets.py --save-all' later")
        return True
    except Exception as e:
        print(f"  ❌ Error: {str(e)}")
        return False


def run_tests():
    """Run basic tests to verify installation."""
    print("\nRunning installation tests...")
    
    try:
        # Try importing key modules
        import cv2
        print("  ✓ OpenCV imported successfully")
        
        import numpy
        print("  ✓ NumPy imported successfully")
        
        from grain_counter import GrainCounter
        print("  ✓ GrainCounter module loaded")
        
        # Quick functionality test
        counter = GrainCounter()
        print("  ✓ GrainCounter initialized")
        
        return True
        
    except ImportError as e:
        print(f"  ❌ Import error: {str(e)}")
        return False
    except Exception as e:
        print(f"  ❌ Error: {str(e)}")
        return False


def print_next_steps():
    """Print next steps for the user."""
    print("\n" + "=" * 70)
    print("🎉 SETUP COMPLETE!")
    print("=" * 70)
    print("\n📝 Quick Start:")
    print("\n  1. Launch GUI Application:")
    print("     python grain_counter_gui.py")
    print("\n  2. Or process an image from command line:")
    print("     python grain_counter.py samples/sample_few_grains.jpg")
    print("\n  3. Or batch process multiple images:")
    print("     python batch_processor.py samples/")
    print("\n📚 Documentation:")
    print("  - QUICKSTART.md - Quick start guide")
    print("  - README.md     - Full documentation")
    print("\n💡 Tips:")
    print("  - Use black background for light-colored grains")
    print("  - Ensure even lighting without shadows")
    print("  - Keep grains in a single layer")
    print("\n" + "=" * 70)


def main():
    """Main setup function."""
    print("=" * 70)
    print("Grain Counter - Setup & Installation")
    print("=" * 70)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    if not create_directories():
        print("\n❌ Setup failed: Could not create directories")
        sys.exit(1)
    
    # Install dependencies
    print("\nWould you like to install dependencies now? (y/n)")
    response = input("> ").strip().lower()
    
    if response in ['y', 'yes']:
        if not install_dependencies():
            print("\n⚠ Warning: Dependency installation failed")
            print("   Try running manually: pip install -r requirements.txt")
    else:
        print("\n⚠ Skipping dependency installation")
        print("   Remember to run: pip install -r requirements.txt")
    
    # Create samples
    print("\nWould you like to create sample images? (y/n)")
    response = input("> ").strip().lower()
    
    if response in ['y', 'yes']:
        create_sample_images()
    
    # Generate presets
    print("\nWould you like to generate configuration presets? (y/n)")
    response = input("> ").strip().lower()
    
    if response in ['y', 'yes']:
        generate_config_presets()
    
    # Run tests
    print("\nWould you like to run installation tests? (y/n)")
    response = input("> ").strip().lower()
    
    if response in ['y', 'yes']:
        if not run_tests():
            print("\n⚠ Warning: Some tests failed")
            print("   The application may not work correctly")
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠ Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        sys.exit(1)

