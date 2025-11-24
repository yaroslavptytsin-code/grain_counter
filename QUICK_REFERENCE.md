# Quick Reference - White Paper Protocol

## 🎯 Quick Start for White Paper Measurements

### Your Workflow: 3-5 Repeated Measurements

```bash
# Step 1: Capture 3-5 images of grains on white paper
# (redistribute grains between each photo)

# Step 2: Run repeated measurements
python repeated_measurements.py image1.jpg image2.jpg image3.jpg --name "Sample_A"

# Step 3: Get automatic statistics:
# - Mean count
# - Standard deviation
# - Coefficient of variation (CV%)
# - Quality assessment
```

---

## 📸 Measurement Checklist

### Before Each Measurement:
- [ ] Clean **white paper** background
- [ ] Grains in **single layer**
- [ ] Camera **directly above** (90°)
- [ ] **Even lighting** (no shadows)
- [ ] All grains **in focus**

### Between Measurements:
- [ ] **Redistribute grains** to new positions
- [ ] Keep same lighting and camera setup
- [ ] Take 3-5 photos total

---

## 💻 Three Ways to Measure

### 1. Interactive Mode (Easiest)
```bash
python repeated_measurements.py
```
Follow the prompts!

### 2. Command Line (Fast)
```bash
python repeated_measurements.py m1.jpg m2.jpg m3.jpg --name "Rice_A"
```

### 3. GUI + Manual Recording
```bash
python grain_counter_gui.py
# Load each image, count, then "Copy to History"
# Export history and calculate averages
```

---

## 📊 Understanding Results

### Good Measurements
```
Mean Count: 245.0 grains
Std Dev: 2.0 grains
CV: 0.82%  ← Lower is better!
Quality: EXCELLENT ✓
```

### Quality Indicators
- **CV < 5%** = Excellent (very consistent)
- **CV 5-10%** = Good (acceptable)
- **CV > 15%** = Poor (redo measurements)

---

## 🔧 White Paper Background

The software **automatically detects** white backgrounds!

You'll see:
```
Background Detected: LIGHT
```

This means it's correctly processing white paper.

---

## 📝 Typical Research Workflow

1. **Prepare sample** on white paper
2. **Take photo #1**
3. **Gently redistribute** grains
4. **Take photo #2**
5. **Redistribute again**
6. **Take photo #3** (or continue to 4-5 photos)
7. **Run repeated_measurements.py**
8. **Review statistics** (check CV%)
9. **Export to CSV** for your records
10. **Use mean count** in your analysis

---

## 📄 Example Command Sequence

```bash
# Process 3 measurements
python repeated_measurements.py \
    sample_a_measurement1.jpg \
    sample_a_measurement2.jpg \
    sample_a_measurement3.jpg \
    --name "Sample_A_Rice"

# Results automatically saved as:
# - measurements_Sample_A_Rice_20251124_103045.csv
# - measurements_Sample_A_Rice_20251124_103045.json
```

---

## 🎨 What Makes a Good Photo?

### ✅ GOOD
- White paper, clean
- Grains spread out
- Sharp focus
- Even lighting
- No shadows

### ❌ BAD
- Wrinkled paper
- Grains stacked
- Blurry image
- Harsh shadows
- Paper with patterns

---

## 🆘 Quick Troubleshooting

**Problem**: CV% too high (>15%)
- Check if grains moved between photos
- Verify image quality is consistent
- Ensure lighting didn't change

**Problem**: Count seems wrong
- Check background is detected as "LIGHT"
- Adjust min_grain_area in settings
- Verify grains are in single layer

**Problem**: Background detected as "DARK" instead of "LIGHT"
- Image may be underexposed
- Increase lighting or camera exposure
- Or manually set background mode

---

## 📖 Full Documentation

- **MEASUREMENT_PROTOCOL.md** - Complete scientific protocol
- **README.md** - Full application documentation
- **QUICKSTART.md** - General quick start guide

---

## 💡 Pro Tips

1. **Use 5 measurements** instead of 3 for better statistics
2. **Take all photos in one session** to maintain consistency
3. **Name files systematically**: sample_m1.jpg, sample_m2.jpg, etc.
4. **Record sample info** in the sample name parameter
5. **Check CV%** - if > 10%, consider why variation occurred

---

**Your typical command:**
```bash
python repeated_measurements.py m1.jpg m2.jpg m3.jpg m4.jpg m5.jpg --name "MyRiceSample"
```

**That's it!** The tool handles everything else. 🌾

