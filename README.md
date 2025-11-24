# Grain Counter - Research Application

A comprehensive computer vision application for accurately counting grains using image processing and machine learning techniques. This application is designed for agricultural research, quality control, and educational purposes.

## 🌾 Features

### Core Functionality
- **Automatic Grain Detection**: Uses advanced computer vision algorithms (Watershed + Connected Components)
- **High Accuracy**: Separates touching and overlapping grains effectively
- **Manual Correction**: Interactive UI for adding/removing grain markers
- **Statistical Analysis**: Provides detailed metrics (count, area, size distribution)
- **Batch Processing**: Process multiple images and track history
- **Export Results**: Save annotated images and export data to CSV

### Technical Highlights
- Traditional image processing approach using OpenCV
- Watershed algorithm for grain separation
- Configurable parameters for different grain types
- Real-time visualization
- Cross-platform compatibility (Windows, macOS, Linux)

## 📋 Requirements

### System Requirements
- Python 3.8 or higher
- 4GB RAM minimum (8GB recommended)
- Display resolution: 1280x720 or higher

### Dependencies
```
opencv-python==4.8.1.78
numpy==1.24.3
Pillow==10.1.0
pandas==2.1.3
```

## 🚀 Installation

### 1. Clone or Download the Repository

```bash
cd grain_counter
```

### 2. Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 💻 Usage

### Method 1: GUI Application (Recommended)

Launch the graphical interface for an interactive experience:

```bash
python grain_counter_gui.py
```

#### GUI Features:
1. **Load Image**: Click "Load Image" to open a grain sample photo
2. **Count Grains**: Click "Count Grains" to run the detection algorithm
3. **Manual Correction**: 
   - Click on empty areas to add a grain marker
   - Click on existing markers to remove them
4. **Adjust Parameters**: Use the Configuration menu to fine-tune detection
5. **Save Results**: Export annotated images and statistics
6. **Batch Analysis**: Add multiple results to history and export to CSV

### Method 2: Command-Line Interface

For quick analysis or automation:

```bash
python grain_counter.py path/to/image.jpg
```

This will:
- Process the image
- Display results in the console
- Save an annotated image (with `_counted.jpg` suffix)
- Show the result in a window

### Method 3: Python API

Integrate grain counting into your own scripts:

```python
from grain_counter import GrainCounter

# Initialize counter
counter = GrainCounter()

# Count grains
count, annotated_image, stats = counter.count_grains('sample.jpg')

print(f"Total grains: {count}")
print(f"Average area: {stats['average_area']:.2f} pixels")

# Save result
import cv2
cv2.imwrite('result.jpg', annotated_image)
```

## 📸 Best Practices for Image Capture

To achieve the best counting accuracy:

### 1. Background
- Use a **high-contrast, uniform background**
- **White paper** works well for most grains (automatically detected)
- Black background also supported for maximum contrast
- The software **automatically detects** background type
- Avoid textured or patterned surfaces

### 2. Lighting
- Use **even, diffuse lighting** to avoid harsh shadows
- Natural indirect light or softbox lighting is ideal
- Avoid direct sunlight or point light sources
- Consider using a flash if built-in

### 3. Camera Setup
- Position camera **directly above** the grains (90° angle)
- Maintain **consistent distance** for comparable results
- Ensure grains are **in focus**
- Use macro mode for small grains

### 4. Grain Arrangement
- Spread grains in a **single layer** (no stacking)
- Minimize touching/overlapping grains when possible
- Ensure all grains are within the frame
- Remove debris and broken pieces if not needed

### 5. Reference Object (Optional)
- Include a coin or ruler for scale calibration
- Keep the reference object at the same level as the grains

## ⚙️ Configuration

### Parameter Tuning

The application uses several configurable parameters:

| Parameter | Description | Default | Range |
|-----------|-------------|---------|-------|
| `blur_kernel` | Size of Gaussian blur filter | (7, 7) | (3, 3) to (15, 15) |
| `morph_kernel` | Size of morphological operations | (3, 3) | (1, 1) to (10, 10) |
| `morph_iterations` | Noise removal intensity | 2 | 1 to 5 |
| `dilation_iterations` | Background expansion | 3 | 1 to 10 |
| `distance_threshold` | Foreground detection sensitivity | 0.7 | 0.1 to 1.0 |
| `min_grain_area` | Minimum grain size (pixels) | 20 | 5 to 200 |
| `max_grain_area` | Maximum grain size (pixels) | 5000 | 100 to 10000 |

### Adjusting for Different Grain Types

**Rice (Long grain)**
```python
config = {
    'min_grain_area': 30,
    'max_grain_area': 200,
    'distance_threshold': 0.6
}
```

**Wheat**
```python
config = {
    'min_grain_area': 20,
    'max_grain_area': 150,
    'distance_threshold': 0.7
}
```

**Corn Kernels**
```python
config = {
    'min_grain_area': 100,
    'max_grain_area': 800,
    'distance_threshold': 0.65
}
```

**Small Seeds (Quinoa, Sesame)**
```python
config = {
    'min_grain_area': 5,
    'max_grain_area': 50,
    'distance_threshold': 0.8
}
```

### Saving/Loading Configurations

```python
# Save configuration
counter.save_config('rice_config.json')

# Load configuration
counter.load_config('rice_config.json')
```

Or use the GUI: **Configuration → Save/Load Config**

## 📊 Understanding the Results

### Output Statistics

```
Total Count: 247
Average Grain Area: 156.32 pixels
Total Grain Area: 38611.04 pixels
Min Area: 89.00 pixels
Max Area: 312.00 pixels
Std Dev Area: 45.23 pixels
```

- **Total Count**: Number of detected grains
- **Average/Min/Max Area**: Size statistics in pixels (use scale calibration for real-world measurements)
- **Std Dev**: Consistency indicator (lower = more uniform)

### Visual Output

- **Green contours**: Detected grain boundaries
- **Blue dots**: Grain centroids
- **Red lines**: Watershed boundaries (touching grains)
- **Green circles** (manual): Added grains
- **Red X marks** (manual): Removed grains

## 🔬 Advanced Features

### Repeated Measurements (NEW!)

For scientific accuracy, measure the same sample 3-5 times and calculate averages:

```bash
python repeated_measurements.py m1.jpg m2.jpg m3.jpg --name "Sample_A"
```

This provides:
- Mean count across all measurements
- Standard deviation
- Coefficient of variation (CV%)
- Quality assessment
- Automatic CSV export with statistics

**See [MEASUREMENT_PROTOCOL.md](MEASUREMENT_PROTOCOL.md) for the complete scientific protocol.**

**Quick reference: [QUICK_REFERENCE.md](QUICK_REFERENCE.md)**

### Batch Processing Script

Create a file `batch_process.py`:

```python
from grain_counter import GrainCounter
import os
import pandas as pd

counter = GrainCounter()
results = []

# Process all images in a folder
image_folder = 'samples/'
for filename in os.listdir(image_folder):
    if filename.endswith(('.jpg', '.png', '.jpeg')):
        image_path = os.path.join(image_folder, filename)
        count, output, stats = counter.count_grains(image_path)
        
        results.append({
            'filename': filename,
            'count': count,
            'avg_area': stats['average_area'],
            'total_area': stats['total_area']
        })
        
        # Save annotated image
        output_path = f"results/{filename}"
        import cv2
        cv2.imwrite(output_path, output)

# Export to CSV
df = pd.DataFrame(results)
df.to_csv('batch_results.csv', index=False)
print(f"Processed {len(results)} images")
```

### Scale Calibration

To convert pixel measurements to real-world units (mm, cm):

1. Include a reference object (e.g., a quarter coin = 24.26 mm diameter)
2. Manually measure the reference object in pixels
3. Calculate scale: `scale = real_size_mm / pixel_size`
4. Apply to all measurements: `real_area = pixel_area * (scale ** 2)`

## 🐛 Troubleshooting

### Issue: Low accuracy / Many false detections

**Solution**:
- Improve image quality (better lighting, focus)
- Use a higher contrast background
- Adjust `min_grain_area` and `max_grain_area` parameters
- Increase `morph_iterations` to remove more noise

### Issue: Touching grains not separated

**Solution**:
- Decrease `distance_threshold` (try 0.5 to 0.6)
- Increase `dilation_iterations`
- Manually separate grains more in photos

### Issue: Some grains not detected

**Solution**:
- Decrease `distance_threshold`
- Lower `min_grain_area`
- Check if grains are shadowed or out of focus

### Issue: GUI window too small/large

**Solution**:
- Use zoom controls in the GUI
- Resize the window
- Press "Fit" button to auto-scale

## 🗺️ Roadmap

### Phase 2: Mobile Application
- [ ] Flutter mobile app
- [ ] Real-time camera processing
- [ ] Cloud synchronization

### Phase 3: Machine Learning
- [ ] Deep learning model (YOLO/Mask R-CNN)
- [ ] Grain type classification
- [ ] Quality assessment (broken vs whole)

### Phase 4: Advanced Features
- [ ] Automatic scale calibration
- [ ] 3D grain volume estimation
- [ ] Multi-grain type detection
- [ ] Web dashboard for data visualization

## 📝 License

This project is provided as-is for research and educational purposes.

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Additional grain type presets
- Performance optimizations
- Mobile app development
- Machine learning model integration
- Documentation and tutorials

## 📧 Support

For issues, questions, or suggestions, please:
1. Check the troubleshooting section
2. Review the parameter tuning guide
3. Open an issue with sample images and error messages

## 🙏 Acknowledgments

- OpenCV community for excellent computer vision tools
- Agricultural research community for domain knowledge
- Contributors and testers

---

**Version**: 1.0.0 (Phase 1 - Proof of Concept)  
**Last Updated**: November 2025  
**Status**: Production-ready for research use

