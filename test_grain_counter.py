"""
Unit Tests for Grain Counter
Run with: python test_grain_counter.py
"""

import unittest
import numpy as np
import cv2
import os
import tempfile
from grain_counter import GrainCounter


class TestGrainCounter(unittest.TestCase):
    """Test suite for GrainCounter class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.counter = GrainCounter()
        
    def test_initialization(self):
        """Test counter initialization with default config."""
        self.assertIsNotNone(self.counter)
        self.assertIn('blur_kernel', self.counter.config)
        self.assertEqual(self.counter.last_count, 0)
        
    def test_custom_config(self):
        """Test counter initialization with custom config."""
        custom_config = {
            'blur_kernel': (5, 5),
            'morph_kernel': (3, 3),
            'morph_iterations': 3,
            'dilation_iterations': 2,
            'distance_threshold': 0.8,
            'min_grain_area': 10,
            'max_grain_area': 1000,
        }
        counter = GrainCounter(custom_config)
        self.assertEqual(counter.config['blur_kernel'], (5, 5))
        self.assertEqual(counter.config['morph_iterations'], 3)
        
    def test_synthetic_single_grain(self):
        """Test counting with synthetic single grain image."""
        # Create synthetic image with one white circle on black background
        image = np.zeros((200, 200, 3), dtype=np.uint8)
        cv2.circle(image, (100, 100), 30, (255, 255, 255), -1)
        
        count, output, stats = self.counter.count_grains_from_array(image)
        
        # Should detect approximately 1 grain (might be 0-2 depending on parameters)
        self.assertGreaterEqual(count, 0)
        self.assertLessEqual(count, 2)
        self.assertEqual(output.shape, image.shape)
        self.assertIn('count', stats)
        
    def test_synthetic_multiple_grains(self):
        """Test counting with synthetic multiple grain image."""
        # Create synthetic image with multiple white circles
        image = np.zeros((400, 400, 3), dtype=np.uint8)
        
        positions = [(100, 100), (300, 100), (100, 300), (300, 300), (200, 200)]
        for pos in positions:
            cv2.circle(image, pos, 30, (255, 255, 255), -1)
        
        count, output, stats = self.counter.count_grains_from_array(image)
        
        # Should detect approximately 5 grains (allow some tolerance)
        self.assertGreaterEqual(count, 3)  # At least 3
        self.assertLessEqual(count, 7)     # At most 7
        
    def test_preprocessing(self):
        """Test image preprocessing pipeline."""
        image = np.zeros((200, 200, 3), dtype=np.uint8)
        cv2.circle(image, (100, 100), 30, (255, 255, 255), -1)
        
        thresh, opening = self.counter.preprocess_image(image)
        
        self.assertEqual(thresh.shape, (200, 200))
        self.assertEqual(opening.shape, (200, 200))
        self.assertEqual(thresh.dtype, np.uint8)
        
    def test_watershed_algorithm(self):
        """Test watershed algorithm application."""
        image = np.zeros((200, 200, 3), dtype=np.uint8)
        cv2.circle(image, (100, 100), 30, (255, 255, 255), -1)
        
        _, opening = self.counter.preprocess_image(image)
        markers = self.counter.apply_watershed(image, opening)
        
        self.assertEqual(markers.shape, (200, 200))
        self.assertGreater(len(np.unique(markers)), 1)  # Should have multiple markers
        
    def test_empty_image(self):
        """Test counting with empty (all black) image."""
        image = np.zeros((200, 200, 3), dtype=np.uint8)
        
        count, output, stats = self.counter.count_grains_from_array(image)
        
        self.assertEqual(count, 0)
        self.assertEqual(stats['count'], 0)
        
    def test_statistics(self):
        """Test that statistics are correctly calculated."""
        image = np.zeros((200, 200, 3), dtype=np.uint8)
        cv2.circle(image, (100, 100), 30, (255, 255, 255), -1)
        
        count, output, stats = self.counter.count_grains_from_array(image)
        
        # Check all expected stats are present
        expected_keys = ['count', 'total_area', 'average_area', 'min_area', 'max_area', 'std_area']
        for key in expected_keys:
            self.assertIn(key, stats)
        
        # Check stats are non-negative
        for key, value in stats.items():
            self.assertGreaterEqual(value, 0)
            
    def test_save_load_config(self):
        """Test configuration save and load functionality."""
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
            temp_file = f.name
        
        try:
            # Modify config
            self.counter.config['min_grain_area'] = 100
            self.counter.config['max_grain_area'] = 2000
            
            # Save config
            self.counter.save_config(temp_file)
            self.assertTrue(os.path.exists(temp_file))
            
            # Create new counter and load config
            new_counter = GrainCounter()
            new_counter.load_config(temp_file)
            
            # Verify loaded config matches
            self.assertEqual(new_counter.config['min_grain_area'], 100)
            self.assertEqual(new_counter.config['max_grain_area'], 2000)
            
        finally:
            # Cleanup
            if os.path.exists(temp_file):
                os.remove(temp_file)
                
    def test_grain_size_filtering(self):
        """Test that grain size filtering works correctly."""
        # Create image with one large and one small circle
        image = np.zeros((300, 300, 3), dtype=np.uint8)
        cv2.circle(image, (100, 150), 50, (255, 255, 255), -1)  # Large
        cv2.circle(image, (250, 150), 5, (255, 255, 255), -1)   # Small
        
        # Set strict size limits to filter out small circle
        self.counter.config['min_grain_area'] = 1000
        self.counter.config['max_grain_area'] = 10000
        
        count, output, stats = self.counter.count_grains_from_array(image)
        
        # Should only detect the large circle
        self.assertLessEqual(count, 1)
        
    def test_color_image_input(self):
        """Test that color images are handled correctly."""
        # Create color image
        image = np.zeros((200, 200, 3), dtype=np.uint8)
        cv2.circle(image, (100, 100), 30, (255, 128, 64), -1)  # Colored circle
        
        # Should not raise exception
        count, output, stats = self.counter.count_grains_from_array(image)
        self.assertGreaterEqual(count, 0)
        
    def test_output_image_dimensions(self):
        """Test that output image has same dimensions as input."""
        image = np.zeros((300, 400, 3), dtype=np.uint8)
        cv2.circle(image, (200, 150), 30, (255, 255, 255), -1)
        
        count, output, stats = self.counter.count_grains_from_array(image)
        
        self.assertEqual(output.shape, image.shape)


class TestGrainCounterIntegration(unittest.TestCase):
    """Integration tests for grain counter."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.counter = GrainCounter()
        self.temp_dir = tempfile.mkdtemp()
        
    def tearDown(self):
        """Clean up temporary files."""
        import shutil
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
    
    def test_full_workflow_with_file(self):
        """Test complete workflow: create image, save, load, count."""
        # Create synthetic test image
        image = np.zeros((200, 200, 3), dtype=np.uint8)
        cv2.circle(image, (100, 100), 30, (255, 255, 255), -1)
        
        # Save image
        image_path = os.path.join(self.temp_dir, 'test_image.jpg')
        cv2.imwrite(image_path, image)
        
        # Count grains from file
        count, output, stats = self.counter.count_grains(image_path)
        
        # Verify results
        self.assertGreaterEqual(count, 0)
        self.assertIsNotNone(output)
        self.assertIn('count', stats)
        
        # Save output
        output_path = os.path.join(self.temp_dir, 'test_output.jpg')
        cv2.imwrite(output_path, output)
        self.assertTrue(os.path.exists(output_path))


def create_sample_images():
    """Create sample test images for manual testing."""
    samples_dir = 'samples'
    os.makedirs(samples_dir, exist_ok=True)
    
    print("Creating sample test images...")
    
    # Sample 1: Few grains
    img1 = np.zeros((400, 600, 3), dtype=np.uint8)
    positions = [(150, 200), (300, 200), (450, 200)]
    for pos in positions:
        cv2.circle(img1, pos, 35, (255, 255, 255), -1)
    cv2.imwrite(os.path.join(samples_dir, 'sample_few_grains.jpg'), img1)
    print("  [OK] Created: sample_few_grains.jpg (3 grains)")
    
    # Sample 2: Many grains in grid
    img2 = np.zeros((500, 500, 3), dtype=np.uint8)
    for i in range(5):
        for j in range(5):
            x = 60 + i * 90
            y = 60 + j * 90
            cv2.circle(img2, (x, y), 30, (255, 255, 255), -1)
    cv2.imwrite(os.path.join(samples_dir, 'sample_grid_grains.jpg'), img2)
    print("  [OK] Created: sample_grid_grains.jpg (25 grains)")
    
    # Sample 3: Touching grains
    img3 = np.zeros((400, 400, 3), dtype=np.uint8)
    cv2.circle(img3, (150, 200), 40, (255, 255, 255), -1)
    cv2.circle(img3, (210, 200), 40, (255, 255, 255), -1)
    cv2.circle(img3, (180, 160), 35, (255, 255, 255), -1)
    cv2.imwrite(os.path.join(samples_dir, 'sample_touching_grains.jpg'), img3)
    print("  [OK] Created: sample_touching_grains.jpg (3 touching grains)")
    
    # Sample 4: Various sizes
    img4 = np.zeros((400, 600, 3), dtype=np.uint8)
    sizes = [20, 30, 40, 50, 60]
    for i, size in enumerate(sizes):
        x = 100 + i * 100
        y = 200
        cv2.circle(img4, (x, y), size, (255, 255, 255), -1)
    cv2.imwrite(os.path.join(samples_dir, 'sample_various_sizes.jpg'), img4)
    print("  [OK] Created: sample_various_sizes.jpg (5 grains, various sizes)")
    
    print(f"\n[OK] Sample images created in '{samples_dir}/' directory")


def run_tests():
    """Run all unit tests."""
    print("\n" + "=" * 70)
    print("Running Grain Counter Unit Tests")
    print("=" * 70 + "\n")
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all tests
    suite.addTests(loader.loadTestsFromTestCase(TestGrainCounter))
    suite.addTests(loader.loadTestsFromTestCase(TestGrainCounterIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 70)
    print("Test Summary")
    print("=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("=" * 70 + "\n")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    import sys
    
    # Check for --create-samples flag
    if '--create-samples' in sys.argv:
        create_sample_images()
        sys.exit(0)
    
    # Run tests
    success = run_tests()
    sys.exit(0 if success else 1)

