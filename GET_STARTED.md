# 🚀 Get Started with Grain Counter

Welcome! Here's everything you need to start counting grains in **5 minutes**.

---

## ⚡ Quick Installation (3 Steps)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Generate Sample Images (Optional)
```bash
python test_grain_counter.py --create-samples
```

### Step 3: Launch the GUI
```bash
python grain_counter_gui.py
```

**Or use the launcher:**
- **Windows**: Double-click `run_gui.bat`
- **Mac/Linux**: Run `./run_gui.sh` (make executable first: `chmod +x run_gui.sh`)

---

## 🎯 Your First Grain Count

### Using the GUI (Recommended)

1. **Click "Load Image"** 
   - Select a sample image from `samples/` folder
   - Or use your own grain photo

2. **Click "Count Grains"**
   - Watch the magic happen!
   - Results appear in seconds

3. **Manual Corrections** (if needed)
   - Click empty areas → Add grain
   - Click markers → Remove false detection

4. **Save Your Results**
   - Click "Save Result Image"
   - Or "Copy to History" for batch analysis

### Using Command Line

```bash
# Count grains in a single image
python grain_counter.py samples/sample_few_grains.jpg

# Process multiple images
python batch_processor.py samples/

# View results
ls samples/results/
```

---

## 📸 Tips for Best Results

### ✅ DO:
- Use a **black background** for light grains
- Use **even, diffuse lighting**
- Position camera **directly above** (90° angle)
- Keep grains in a **single layer**
- Use **high resolution** images

### ❌ DON'T:
- Use textured/patterned backgrounds
- Create harsh shadows
- Stack grains on top of each other
- Use blurry or out-of-focus images

---

## 🔧 Configuration for Different Grains

### Generate All Presets
```bash
python config_presets.py --save-all
```

This creates configs for: Rice, Wheat, Corn, Beans, Quinoa, and more!

### Use a Preset

**Command Line:**
```bash
python grain_counter.py image.jpg --config configs/rice_long_config.json
```

**GUI:**
1. Go to **Configuration → Load Config**
2. Select the appropriate preset

---

## 📊 Working with Results

### View Statistics
All processing shows:
- **Total Count**: Number of grains
- **Average Area**: Mean grain size
- **Size Distribution**: Min, max, standard deviation

### Export Data
1. Process multiple images
2. Click "Copy to History" after each
3. Click **File → Export History**
4. Open the CSV in Excel or your favorite spreadsheet

### Batch Processing
```bash
python batch_processor.py samples/
# Results saved to:
# - samples/results/ (images)
# - samples/results.csv (data)
```

---

## 🆘 Common Issues & Solutions

### Issue: "Module not found" error
**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: Too many false detections
**Solution:** Adjust parameters
1. Open GUI
2. Go to **Configuration → Adjust Parameters**
3. Increase **Min Grain Area**

### Issue: Grains not detected
**Solution:** Lower threshold
1. Decrease **Min Grain Area**
2. Or decrease **Distance Threshold** to 0.5-0.6

### Issue: Touching grains not separated
**Solution:** Use lower distance threshold
1. Set **Distance Threshold** to 0.5-0.6
2. May require manual correction

---

## 📚 Learn More

- **[QUICKSTART.md](QUICKSTART.md)** - Detailed quick start guide
- **[README.md](README.md)** - Full documentation
- **[PROJECT_ROADMAP.md](PROJECT_ROADMAP.md)** - Future features
- **[CHANGELOG.md](CHANGELOG.md)** - Version history

---

## 🎓 Example Workflows

### Research Workflow
```bash
# 1. Generate presets
python config_presets.py --save-all

# 2. Test on one image
python grain_counter.py test_sample.jpg --config configs/rice_long_config.json

# 3. Process entire dataset
python batch_processor.py dataset/ --config configs/rice_long_config.json

# 4. Analyze results.csv in your favorite tool
```

### Quality Control Workflow
```bash
# 1. Launch GUI
python grain_counter_gui.py

# 2. Load and count each sample
# 3. Use manual correction for precision
# 4. Export history for records

# Results tracked with timestamps
```

### Comparison Study Workflow
```bash
# Process samples with different methods
python batch_processor.py samples/ --config configs/wheat_config.json
python batch_processor.py samples/ --config configs/barley_config.json

# Compare results.csv files
```

---

## ✨ Advanced Features

### Custom Configuration
```python
from grain_counter import GrainCounter

counter = GrainCounter({
    'min_grain_area': 50,
    'max_grain_area': 300,
    'distance_threshold': 0.65
})

count, output, stats = counter.count_grains('image.jpg')
print(f"Found {count} grains!")
```

### Programmatic Processing
```python
from grain_counter import GrainCounter
import pandas as pd

counter = GrainCounter()
results = []

for image_path in my_image_list:
    count, output, stats = counter.count_grains(image_path)
    results.append({
        'image': image_path,
        'count': count,
        'avg_area': stats['average_area']
    })

df = pd.DataFrame(results)
df.to_csv('my_results.csv')
```

---

## 🎉 You're Ready!

That's it! You now know how to:
- ✅ Install and run Grain Counter
- ✅ Process images with GUI or command line
- ✅ Configure for different grain types
- ✅ Export and analyze results
- ✅ Troubleshoot common issues

**Start counting grains now:**
```bash
python grain_counter_gui.py
```

Happy counting! 🌾

---

**Need Help?** Check the full [README.md](README.md) or review the troubleshooting section.

