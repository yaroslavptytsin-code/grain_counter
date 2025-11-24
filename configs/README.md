# Configuration Presets Directory

This directory contains pre-tuned configuration files for different grain types.

## Generating Presets

To generate all configuration presets, run:

```bash
python config_presets.py --save-all
```

This will create configuration files for:
- Rice (long and short grain)
- Wheat
- Corn
- Beans (small and large)
- Quinoa
- Sesame
- Barley
- Oats
- Lentils

## Using Configuration Files

### Command Line
```bash
python grain_counter.py image.jpg --config configs/rice_long_config.json
```

### GUI Application
1. Open the GUI: `python grain_counter_gui.py`
2. Go to: **Configuration → Load Config**
3. Select the appropriate config file

### Batch Processing
```bash
python batch_processor.py samples/ --config configs/wheat_config.json
```

## Configuration Parameters

Each configuration file contains:

```json
{
    "blur_kernel": [7, 7],          // Gaussian blur size
    "morph_kernel": [3, 3],         // Morphological operation size
    "morph_iterations": 2,          // Noise removal intensity
    "dilation_iterations": 3,       // Background expansion
    "distance_threshold": 0.7,      // Foreground detection (0.0-1.0)
    "min_grain_area": 20,           // Minimum grain size (pixels)
    "max_grain_area": 5000          // Maximum grain size (pixels)
}
```

## Creating Custom Configurations

### Method 1: GUI
1. Open the GUI and load an image
2. Count grains
3. Go to: **Configuration → Adjust Parameters**
4. Tune parameters until satisfied
5. Go to: **Configuration → Save Config**

### Method 2: Manual
1. Copy an existing config file
2. Modify the parameters
3. Save with a descriptive name
4. Test with your images

### Method 3: Python Script
```python
from grain_counter import GrainCounter

counter = GrainCounter()
counter.config['min_grain_area'] = 50
counter.config['distance_threshold'] = 0.65
counter.save_config('configs/my_custom_config.json')
```

## Parameter Tuning Guide

### Too Many False Detections
- Increase `min_grain_area`
- Increase `morph_iterations`

### Grains Not Detected
- Decrease `min_grain_area`
- Decrease `distance_threshold`

### Touching Grains Not Separated
- Decrease `distance_threshold` (try 0.5-0.6)
- Increase `dilation_iterations`

### Noisy Results
- Increase `blur_kernel` (must be odd numbers)
- Increase `morph_iterations`

## Preset Recommendations

| Grain Type | Recommended Config |
|------------|-------------------|
| Long grain rice | `rice_long_config.json` |
| Short grain rice | `rice_short_config.json` |
| Wheat | `wheat_config.json` |
| Corn kernels | `corn_config.json` |
| Black beans | `beans_small_config.json` |
| Lima beans | `beans_large_config.json` |
| Quinoa | `quinoa_config.json` |
| Sesame seeds | `sesame_config.json` |
| Barley | `barley_config.json` |
| Oats | `oats_config.json` |
| Lentils | `lentils_config.json` |

## Tips

- Start with the closest preset to your grain type
- Fine-tune parameters using the GUI
- Save custom configurations for reuse
- Test on multiple images before batch processing
- Document your custom configurations

