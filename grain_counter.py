"""
Grain Counter - Core Computer Vision Module
Copyright (c) 2025 Grain Counter Research Application. All rights reserved.

Uses traditional image processing with OpenCV for accurate grain counting
Supports both white and black backgrounds with automatic detection
"""

import cv2
import numpy as np
from typing import Tuple, Dict, List
import json


class GrainCounter:
    """
    Main class for grain counting using computer vision techniques.
    Implements watershed algorithm and connected components analysis.
    Supports both white and black backgrounds.
    """
    
    def __init__(self, config: Dict = None):
        """
        Initialize the GrainCounter with configurable parameters.
        
        Args:
            config: Dictionary containing processing parameters
        """
        self.config = config or self._default_config()
        self.last_image = None
        self.last_markers = None
        self.last_count = 0
        self.grain_contours = []
        self.background_mode = 'auto'  # 'auto', 'dark', 'light'
        
    def _default_config(self) -> Dict:
        """Return default configuration parameters."""
        return {
            'blur_kernel': (7, 7),
            'morph_kernel': (3, 3),
            'morph_iterations': 2,
            'dilation_iterations': 3,
            'distance_threshold': 0.7,
            'min_grain_area': 20,
            'max_grain_area': 5000,
            'background_mode': 'auto',  # 'auto', 'dark', 'light'
        }
    
    def detect_background_mode(self, image: np.ndarray) -> str:
        """
        Automatically detect if background is dark or light.
        
        Args:
            image: Input BGR image
            
        Returns:
            'dark' or 'light' indicating background type
        """
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        mean_brightness = np.mean(gray)
        
        # If mean brightness > 127, background is likely light (white paper)
        return 'light' if mean_brightness > 127 else 'dark'
    
    def preprocess_image(self, image: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """
        Preprocess the input image for grain detection.
        Handles both white and black backgrounds.
        
        Args:
            image: Input BGR image
            
        Returns:
            Tuple of (thresholded image, opened image)
        """
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Detect background mode if set to auto
        if self.config.get('background_mode', 'auto') == 'auto':
            self.background_mode = self.detect_background_mode(image)
        else:
            self.background_mode = self.config['background_mode']
        
        # Apply Gaussian Blur to reduce noise
        blurred = cv2.GaussianBlur(gray, self.config['blur_kernel'], 0)
        
        # Apply Otsu's thresholding
        _, thresh = cv2.threshold(
            blurred, 0, 255, 
            cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
        )
        
        # For light backgrounds (white paper), invert the threshold
        if self.background_mode == 'light':
            thresh = cv2.bitwise_not(thresh)
        
        # Use morphological operations to remove small noise
        kernel = np.ones(self.config['morph_kernel'], np.uint8)
        opening = cv2.morphologyEx(
            thresh, cv2.MORPH_OPEN, kernel, 
            iterations=self.config['morph_iterations']
        )
        
        return thresh, opening
    
    def apply_watershed(self, image: np.ndarray, opening: np.ndarray) -> np.ndarray:
        """
        Apply watershed algorithm to separate touching grains.
        
        Args:
            image: Original BGR image
            opening: Preprocessed binary image
            
        Returns:
            Markers array from watershed algorithm
        """
        kernel = np.ones(self.config['morph_kernel'], np.uint8)
        
        # Identify the sure background area
        sure_bg = cv2.dilate(
            opening, kernel, 
            iterations=self.config['dilation_iterations']
        )
        
        # Apply distance transform to find sure foreground
        dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
        
        # Threshold to get sure foreground
        threshold_value = self.config['distance_threshold'] * dist_transform.max()
        _, sure_fg = cv2.threshold(
            dist_transform, threshold_value, 255, 0
        )
        sure_fg = np.uint8(sure_fg)
        
        # Find unknown region
        unknown = cv2.subtract(sure_bg, sure_fg)
        
        # Label markers for watershed
        _, markers = cv2.connectedComponents(sure_fg)
        
        # Add 1 to all labels so background is not 0, but 1
        markers = markers + 1
        
        # Mark the unknown region with 0
        markers[unknown == 255] = 0
        
        # Apply watershed
        markers = cv2.watershed(image, markers)
        
        return markers
    
    def count_grains(self, image_path: str) -> Tuple[int, np.ndarray]:
        """
        Count grains in an image file.
        
        Args:
            image_path: Path to the input image
            
        Returns:
            Tuple of (count, annotated image)
        """
        # Load image
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Could not load image from {image_path}")
        
        return self.count_grains_from_array(image)
    
    def count_grains_from_array(self, image: np.ndarray) -> Tuple[int, np.ndarray, Dict]:
        """
        Count grains from a numpy array image.
        
        Args:
            image: Input BGR image as numpy array
            
        Returns:
            Tuple of (count, annotated image, statistics dictionary)
        """
        self.last_image = image.copy()
        
        # Preprocess
        thresh, opening = self.preprocess_image(image)
        
        # Apply watershed algorithm
        markers = self.apply_watershed(image, opening)
        self.last_markers = markers
        
        # Create output image
        output = image.copy()
        
        # Mark boundaries in red
        output[markers == -1] = [0, 0, 255]
        
        # Find contours and filter by area
        self.grain_contours = []
        grain_areas = []
        
        # Get unique marker labels (excluding background=1 and boundary=-1)
        unique_markers = np.unique(markers)
        valid_markers = unique_markers[(unique_markers > 1)]
        
        for marker in valid_markers:
            # Create mask for this marker
            mask = np.zeros(markers.shape, dtype=np.uint8)
            mask[markers == marker] = 255
            
            # Find contours
            contours, _ = cv2.findContours(
                mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
            )
            
            if contours:
                contour = contours[0]
                area = cv2.contourArea(contour)
                
                # Filter by area
                if self.config['min_grain_area'] <= area <= self.config['max_grain_area']:
                    self.grain_contours.append(contour)
                    grain_areas.append(area)
                    
                    # Draw contour and centroid
                    cv2.drawContours(output, [contour], -1, (0, 255, 0), 2)
                    
                    # Calculate and draw centroid
                    M = cv2.moments(contour)
                    if M["m00"] != 0:
                        cX = int(M["m10"] / M["m00"])
                        cY = int(M["m01"] / M["m00"])
                        cv2.circle(output, (cX, cY), 3, (255, 0, 0), -1)
        
        # Calculate statistics
        self.last_count = len(self.grain_contours)
        
        stats = {
            'count': self.last_count,
            'total_area': sum(grain_areas) if grain_areas else 0,
            'average_area': np.mean(grain_areas) if grain_areas else 0,
            'min_area': min(grain_areas) if grain_areas else 0,
            'max_area': max(grain_areas) if grain_areas else 0,
            'std_area': np.std(grain_areas) if grain_areas else 0,
            'background_detected': self.background_mode,
        }
        
        # Add count text to image
        font = cv2.FONT_HERSHEY_SIMPLEX
        text = f"Count: {self.last_count}"
        bg_text = f"Background: {self.background_mode}"
        cv2.putText(output, text, (10, 30), font, 1, (0, 255, 255), 2)
        cv2.putText(output, bg_text, (10, 60), font, 0.6, (0, 255, 255), 2)
        
        return self.last_count, output, stats
    
    def save_config(self, filepath: str):
        """Save current configuration to a JSON file."""
        with open(filepath, 'w') as f:
            json.dump(self.config, f, indent=4)
    
    def load_config(self, filepath: str):
        """Load configuration from a JSON file."""
        with open(filepath, 'r') as f:
            self.config = json.load(f)


def main():
    """Example usage of the GrainCounter class."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python grain_counter.py <image_path>")
        print("Example: python grain_counter.py samples/rice_sample.jpg")
        sys.exit(1)
    
    image_path = sys.argv[1]
    
    # Create counter with default config
    counter = GrainCounter()
    
    try:
        # Count grains
        count, output, stats = counter.count_grains(image_path)
        
        # Print results
        print(f"\n{'='*50}")
        print(f"Grain Counting Results")
        print(f"{'='*50}")
        print(f"Background Detected: {stats['background_detected'].upper()}")
        print(f"Total Count: {count}")
        print(f"Average Grain Area: {stats['average_area']:.2f} pixels")
        print(f"Total Grain Area: {stats['total_area']:.2f} pixels")
        print(f"Min Area: {stats['min_area']:.2f} pixels")
        print(f"Max Area: {stats['max_area']:.2f} pixels")
        print(f"Std Dev Area: {stats['std_area']:.2f} pixels")
        print(f"{'='*50}\n")
        
        # Save output image
        output_path = image_path.rsplit('.', 1)[0] + '_counted.jpg'
        cv2.imwrite(output_path, output)
        print(f"Output saved to: {output_path}")
        
        # Display result
        cv2.imshow('Grain Count Result', output)
        print("Press any key to close...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
