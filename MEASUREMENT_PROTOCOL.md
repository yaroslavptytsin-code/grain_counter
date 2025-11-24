# Grain Counting Measurement Protocol

## Scientific Methodology for Repeated Measurements

This protocol follows standard scientific measurement practices for accurate and reproducible grain counting.

---

## 📋 Protocol Overview

### Objective
To accurately count grains on **white paper** using **repeated measurements** (3-5 times) and calculate **average values** with statistical confidence.

### Why Repeated Measurements?
- Reduces random error
- Provides statistical confidence
- Identifies outliers
- Improves reproducibility
- Follows scientific best practices

---

## 🔬 Standard Measurement Protocol

### Materials Needed
1. **White paper** (A4 or larger, clean, non-glossy)
2. **Camera** or smartphone with good resolution
3. **Consistent lighting** source
4. **Grain sample** to be counted
5. **Computer** with Grain Counter software installed

### Setup Requirements
- **Background**: White paper, clean and flat
- **Lighting**: Even, diffuse lighting (no harsh shadows)
- **Camera**: Mounted or stabilized, positioned directly above (90°)
- **Distance**: Consistent distance for all measurements
- **Environment**: Minimize vibrations and air currents

---

## 📸 Step-by-Step Procedure

### Part 1: Sample Preparation

1. **Prepare the white paper**
   - Use clean, wrinkle-free white paper
   - Ensure no stains, marks, or discoloration
   - Place on a stable, flat surface

2. **Spread the grains**
   - Place grains on the white paper
   - Spread in a **single layer** (no stacking)
   - Minimize overlapping
   - Ensure all grains are within the imaging area

3. **Set up camera**
   - Position directly above the sample (90° angle)
   - Maintain consistent height
   - Use tripod or stable mount if available
   - Mark the position for consistency

### Part 2: Image Capture (3-5 Times)

For each measurement:

1. **Take the photograph**
   - Ensure focus is sharp
   - Check that all grains are in frame
   - Verify lighting is even

2. **Gently redistribute the grains**
   - Carefully move grains to new random positions
   - Keep them on the same white paper
   - Maintain single-layer arrangement
   - This creates true independent measurements

3. **Repeat capture**
   - Take 2nd photograph with redistributed grains
   - Continue for 3-5 total measurements
   - Name files systematically (e.g., sample1_m1.jpg, sample1_m2.jpg, etc.)

**Important**: Each measurement should have grains in **different positions** to ensure independence.

---

## 💻 Using the Repeated Measurements Tool

### Method 1: Interactive Mode (Easiest)

```bash
python repeated_measurements.py
```

Follow the prompts:
1. Enter sample name (e.g., "Rice_Sample_A")
2. Enter number of measurements (3-5 recommended)
3. Provide image paths for each measurement
4. Review the automatic statistical analysis
5. Export results to CSV and JSON

### Method 2: Command Line (Fast)

```bash
python repeated_measurements.py \
    sample1_m1.jpg \
    sample1_m2.jpg \
    sample1_m3.jpg \
    --name "Rice_Sample_A"
```

This will:
- Process all 3 images
- Calculate average count
- Compute standard deviation
- Calculate coefficient of variation
- Export results automatically

### Method 3: GUI with Manual Recording

```bash
python grain_counter_gui.py
```

For each measurement:
1. Load image
2. Count grains
3. Click "Copy to History"
4. Repeat for all measurements
5. Export history to CSV
6. Calculate averages in spreadsheet software

---

## 📊 Understanding the Results

### Key Statistics Provided

**Mean Count**: Average number of grains across all measurements
```
Example: (245 + 247 + 243) / 3 = 245.0 grains
```

**Standard Deviation (SD)**: Measure of measurement variability
```
Lower SD = more consistent measurements
Example: SD = 2.0 grains
```

**Coefficient of Variation (CV%)**: Relative variability
```
CV% = (SD / Mean) × 100
Example: (2.0 / 245.0) × 100 = 0.82%
```

**Quality Assessment Based on CV%**:
- **Excellent**: CV < 5% (very consistent)
- **Good**: CV 5-10% (acceptable variation)
- **Acceptable**: CV 10-15% (higher variation)
- **Poor**: CV > 15% (inconsistent, check methodology)

### Example Output

```
==================================================
REPEATED MEASUREMENTS SUMMARY
==================================================
Sample: Rice_Sample_A
Number of measurements: 3

Individual Measurements:
Measurement #1: 245 grains (Avg Area: 156.32 px²)
Measurement #2: 247 grains (Avg Area: 158.11 px²)
Measurement #3: 243 grains (Avg Area: 155.87 px²)

STATISTICAL ANALYSIS:
Mean Count:        245.00 grains
Standard Deviation: 2.00 grains
Coefficient of Variation: 0.82%
Range:             243 - 247 grains
Median Count:      245.0 grains

Measurement Quality: EXCELLENT
(CV = 0.82%, Lower is better)
==================================================
```

---

## 📝 Data Recording Template

### Manual Recording Sheet

| Measurement | Image File | Count | Avg Area (px²) | Notes |
|------------|------------|-------|----------------|-------|
| 1 | sample1_m1.jpg | 245 | 156.32 | Good lighting |
| 2 | sample1_m2.jpg | 247 | 158.11 | - |
| 3 | sample1_m3.jpg | 243 | 155.87 | - |
| **AVERAGE** | - | **245.0** | **156.77** | - |
| **STD DEV** | - | **2.00** | **1.13** | - |
| **CV (%)** | - | **0.82%** | **0.72%** | - |

---

## ✅ Quality Control Checklist

Before each measurement session:

- [ ] White paper is clean and flat
- [ ] Lighting is even and consistent
- [ ] Camera is positioned correctly (90° angle)
- [ ] All grains are in single layer
- [ ] Focus is sharp
- [ ] No shadows or glare

During measurements:

- [ ] Grains redistributed between measurements
- [ ] Same camera settings used
- [ ] Same lighting conditions maintained
- [ ] All images captured with consistent quality

After measurements:

- [ ] All images reviewed for quality
- [ ] CV% calculated and acceptable
- [ ] Results documented
- [ ] Files properly named and saved

---

## 🎯 Best Practices

### For Highest Accuracy:

1. **Use 5 measurements** instead of 3 for better statistics
2. **Redistribute grains completely** between measurements
3. **Maintain identical conditions** for all photos
4. **Check image quality** before processing
5. **Record environmental conditions** (lighting, temperature)
6. **Use reference object** (coin, ruler) for scale calibration

### Common Mistakes to Avoid:

❌ Using the same image multiple times (not independent)  
❌ Stacking grains or overlapping heavily  
❌ Changing lighting between measurements  
❌ Moving camera position  
❌ Using wrinkled or dirty paper  
❌ Accepting high CV% without investigation  

---

## 📈 When to Repeat the Entire Procedure

Repeat all measurements if:
- CV% > 15%
- One measurement is clearly an outlier
- Image quality was poor
- Setup conditions changed during measurements
- Unexpected external interference occurred

---

## 💾 Data Export and Analysis

### Exported CSV Format

```csv
measurement_num,timestamp,image_path,count,avg_area,...
1,2025-11-24 10:15:30,sample1_m1.jpg,245,156.32,...
2,2025-11-24 10:17:45,sample1_m2.jpg,247,158.11,...
3,2025-11-24 10:19:52,sample1_m3.jpg,243,155.87,...
AVERAGE,,,245.00,156.77,...
STD DEV,,,2.00,1.13,...
CV (%),,, 0.82,0.72,...
```

### Using Results in Research

The CSV can be:
- Imported into Excel, GraphPad, or statistical software
- Used for further statistical analysis
- Included in research papers
- Combined with other experimental data
- Used for quality control charts

---

## 📞 Support

For questions about the measurement protocol:
- See [README.md](README.md) for general documentation
- Check [QUICKSTART.md](QUICKSTART.md) for software usage
- Review troubleshooting section for common issues

---

## 📚 References

This protocol follows guidelines from:
- ISO 3310-1 (Sieve analysis methodology)
- ASABE S319.4 (Method of determining grain bulk density)
- Standard practices for repeated measurements in analytical chemistry

---

**Version**: 1.0  
**Last Updated**: November 2025  
**Application**: Grain Counter v1.0.0

