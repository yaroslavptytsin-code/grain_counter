# 🌾 START HERE - Grain Counter with White Paper & Repeated Measurements

## 🎉 Welcome!

You now have a **complete grain counting research application** with support for:
- ✅ **White paper backgrounds** (automatically detected!)
- ✅ **Repeated measurements** (3-5 times for scientific accuracy)
- ✅ **Automatic averaging** and statistical analysis
- ✅ **Quality assessment** (CV% indicators)

---

## ⚡ Quick Start (2 Minutes)

### For Your Workflow: White Paper + Repeated Measurements

```bash
# Step 1: Install dependencies (one time only)
pip install -r requirements.txt

# Step 2: Take 3-5 photos of your grains on white paper
#         (Redistribute grains between each photo!)

# Step 3: Process and get averages
python repeated_measurements.py photo1.jpg photo2.jpg photo3.jpg --name "Sample_A"

# Done! You'll get:
# - Mean count: 245.0 grains
# - Standard deviation: 2.0 grains
# - CV%: 0.82% (quality indicator)
# - Results exported to CSV automatically
```

---

## 📸 Your Measurement Protocol

### What You Need:
- **White paper** (A4 or larger, clean)
- **Camera** (phone camera is fine)
- **Good lighting** (even, no harsh shadows)

### How to Measure:

1. **Spread grains** on white paper (single layer)
2. **Take photo #1** (from directly above)
3. **Gently redistribute** the grains (new positions)
4. **Take photo #2**
5. **Redistribute again**
6. **Take photo #3** (or continue to photo #4, #5)
7. **Process all photos** together with the tool

### Why Redistribute?
Moving grains between photos creates **independent measurements**, which is crucial for valid statistics!

---

## 💻 Three Ways to Use the Software

### 1. Repeated Measurements (RECOMMENDED for research)

```bash
python repeated_measurements.py m1.jpg m2.jpg m3.jpg --name "Sample_ID"
```

**Best for:**
- Research papers
- Quality control
- Scientific accuracy
- Statistical confidence

**You get:**
- Mean count ± standard deviation
- Coefficient of variation (CV%)
- Quality assessment
- Automatic CSV export

### 2. GUI Application (visual interface)

```bash
python grain_counter_gui.py
```

**Best for:**
- First-time users
- Visual verification
- Manual corrections
- Parameter tuning

### 3. Single Image (quick check)

```bash
python grain_counter.py sample.jpg
```

**Best for:**
- Quick counts
- Testing
- Demonstrations

---

## 📊 Understanding Your Results

### Example Output:

```
======================================================
REPEATED MEASUREMENTS SUMMARY
======================================================
Sample: Rice_Sample_A
Number of measurements: 3

Individual Measurements:
Measurement #1: 245 grains
Measurement #2: 247 grains
Measurement #3: 243 grains

STATISTICAL ANALYSIS:
Mean Count:        245.00 grains  ← USE THIS VALUE
Standard Deviation: 2.00 grains
Coefficient of Variation: 0.82%  ← QUALITY INDICATOR
Range:             243 - 247 grains

Measurement Quality: EXCELLENT ✓
======================================================
```

### Quality Guide (CV%):
- **< 5%** = Excellent (use in publications)
- **5-10%** = Good (acceptable)
- **> 15%** = Poor (redo measurements)

---

## 📁 Project Files Overview

### Main Programs:
- **repeated_measurements.py** ⭐ NEW! For 3-5 repeated measurements
- **grain_counter_gui.py** - Visual interface
- **grain_counter.py** - Command-line tool
- **batch_processor.py** - Process many images

### Documentation (Read These!):
- **QUICK_REFERENCE.md** ⭐ ONE-PAGE quick guide
- **MEASUREMENT_PROTOCOL.md** ⭐ Complete scientific protocol
- **UPDATE_NOTES.md** ⭐ What's new in this version
- **GET_STARTED.md** - Getting started guide
- **README.md** - Full documentation

### Folders:
- **samples/** - Test images (4 samples included)
- **configs/** - Configuration presets (11 grain types)

---

## 🎯 Common Tasks

### Task: Count grains on white paper (single count)
```bash
python grain_counter.py my_sample.jpg
# Automatically detects white background!
```

### Task: Research measurement (3-5 repeats)
```bash
python repeated_measurements.py m1.jpg m2.jpg m3.jpg --name "Sample_001"
```

### Task: Interactive session
```bash
python repeated_measurements.py
# Follow the prompts - easiest way!
```

### Task: Process many samples
```bash
python batch_processor.py image_folder/
```

### Task: Use GUI for visual verification
```bash
python grain_counter_gui.py
```

---

## ✅ Checklist for Good Measurements

Before taking photos:
- [ ] White paper is clean and flat
- [ ] Grains spread in single layer
- [ ] Camera positioned directly above (90°)
- [ ] Lighting is even (no harsh shadows)
- [ ] All grains in focus

For each measurement:
- [ ] Photo taken from same position
- [ ] Grains redistributed between photos
- [ ] Same lighting maintained
- [ ] Image quality checked

After processing:
- [ ] CV% is acceptable (< 10%)
- [ ] Results look reasonable
- [ ] Data exported for records

---

## 🔧 Configuration Tips

### For Different Grain Types:

Generate all presets:
```bash
python config_presets.py --save-all
```

Use a preset:
```bash
python repeated_measurements.py m1.jpg m2.jpg m3.jpg \
    --name "Sample" \
    --config configs/rice_long_config.json
```

### Available Presets:
- rice_long, rice_short
- wheat, corn, barley, oats
- beans_small, beans_large
- quinoa, sesame, lentils

---

## 📖 Where to Learn More

### New to the software?
1. Read **QUICK_REFERENCE.md** (1 page)
2. Try: `python grain_counter_gui.py`
3. Follow examples in **GET_STARTED.md**

### Ready for research?
1. Read **MEASUREMENT_PROTOCOL.md**
2. Practice with sample images
3. Use **repeated_measurements.py** for your samples

### Need full details?
1. Read **README.md** (complete documentation)
2. Check **UPDATE_NOTES.md** (what's new)
3. See **PROJECT_ROADMAP.md** (future features)

---

## 💡 Pro Tips

1. **Always redistribute grains** between measurements
2. **Use 5 measurements** instead of 3 for best statistics
3. **Check CV%** - if > 10%, investigate why
4. **Name samples systematically**: Sample_001_m1.jpg, Sample_001_m2.jpg, etc.
5. **Keep a lab notebook** with sample details and conditions

---

## 🆘 Quick Troubleshooting

**"Background detected as DARK but I used white paper"**
→ Image may be underexposed. Increase lighting or camera exposure.

**"Count seems too low/high"**
→ Adjust parameters in GUI: Configuration → Adjust Parameters
→ Or use appropriate preset for your grain type

**"CV% is high (>15%)"**
→ Check that grains were redistributed between photos
→ Verify consistent lighting and camera position
→ Review image quality

**"Module not found error"**
→ Install dependencies: `pip install -r requirements.txt`

---

## 🎓 Example Research Workflow

```bash
# 1. Generate presets
python config_presets.py --save-all

# 2. Practice with samples
python repeated_measurements.py \
    samples/sample_few_grains.jpg \
    samples/sample_grid_grains.jpg \
    samples/sample_touching_grains.jpg

# 3. Process your real samples
python repeated_measurements.py \
    rice_sample_a_m1.jpg \
    rice_sample_a_m2.jpg \
    rice_sample_a_m3.jpg \
    rice_sample_a_m4.jpg \
    rice_sample_a_m5.jpg \
    --name "Rice_Batch_A_Sample_1" \
    --config configs/rice_long_config.json

# 4. Results are in CSV - import to Excel/GraphPad/R for analysis
```

---

## 📞 Need Help?

1. **Quick answer?** → QUICK_REFERENCE.md
2. **Protocol question?** → MEASUREMENT_PROTOCOL.md
3. **Software question?** → README.md (Troubleshooting section)
4. **What's new?** → UPDATE_NOTES.md

---

## 🎉 You're Ready!

**Your typical workflow:**

```bash
# 1. Take 3-5 photos (redistribute between each)
# 2. Run this:
python repeated_measurements.py photo1.jpg photo2.jpg photo3.jpg --name "Sample_ID"
# 3. Check CV% (should be < 10%)
# 4. Use the mean count in your analysis!
```

**That's it! Happy counting!** 🌾📊

---

**Version**: 1.1.0 (with white paper + repeated measurements)  
**Quick Support**: See QUICK_REFERENCE.md  
**Full Protocol**: See MEASUREMENT_PROTOCOL.md

