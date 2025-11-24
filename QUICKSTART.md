# Quick Start Guide - Grain Counter

Get started with grain counting in 5 minutes!

## 🚀 Installation

### Step 1: Install Python
Make sure you have Python 3.8 or higher installed:
```bash
python --version
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

That's it! You're ready to count grains.

## 📱 Using the GUI (Easiest Method)

### Launch the Application
```bash
python grain_counter_gui.py
```

### Basic Workflow
1. **Click "Load Image"** → Select your grain photo
2. **Click "Count Grains"** → Automatic detection runs
3. **Manual Corrections** (if needed):
   - Click empty areas to add grains
   - Click markers to remove false detections
4. **Save Results** → Export annotated image and statistics

### Tips for Best Results
- Use a **black background** for light grains
- Ensure **good lighting** (avoid shadows)
- Keep grains in a **single layer**
- Position camera **directly above** grains

## 💻 Command-Line Usage

Quick count from terminal:
```bash
python grain_counter.py my_grain_image.jpg
```

This will:
- Count grains automatically
- Show results in console
- Save `my_grain_image_counted.jpg`
- Display the result image

## 📊 Batch Processing

Process multiple images at once:
```bash
python batch_processor.py samples/
```

Results will be saved to:
- `samples/results/` - Annotated images
- `samples/results.csv` - Spreadsheet with all counts

## 🎯 Sample Images

Generate test images to try the system:
```bash
python test_grain_counter.py --create-samples
```

This creates 4 sample images in `samples/` directory.

## ⚙️ Configuration for Different Grains

### Generate All Presets
```bash
python config_presets.py --save-all
```

This creates configurations for:
- Rice (long & short grain)
- Wheat
- Corn
- Beans (small & large)
- Quinoa
- And more!

### Use a Preset
```bash
python grain_counter.py my_image.jpg --config configs/rice_long_config.json
```

Or in the GUI: **Configuration → Load Config**

## 🔧 Troubleshooting Quick Fixes

### Problem: Too many false detections
**Solution**: Increase `min_grain_area` in Configuration

### Problem: Grains not detected
**Solution**: Decrease `min_grain_area` or `distance_threshold`

### Problem: Touching grains not separated
**Solution**: Decrease `distance_threshold` to 0.5-0.6

## 📖 Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Adjust parameters in GUI: **Configuration → Adjust Parameters**
- Try batch processing for your research dataset
- Export results to CSV for analysis

## 💡 Example Workflow

```bash
# 1. Create sample images to test
python test_grain_counter.py --create-samples

# 2. Try the GUI
python grain_counter_gui.py

# 3. Or process all samples in batch
python batch_processor.py samples/

# 4. View results
# - Check samples/results/ folder
# - Open samples/results.csv in Excel
```

## 🆘 Getting Help

- Check [README.md](README.md) for detailed documentation
- Review the "Troubleshooting" section
- Run tests: `python test_grain_counter.py`

Happy counting! 🌾

