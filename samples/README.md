# Sample Images Directory

This directory contains sample grain images for testing the Grain Counter application.

## Generating Sample Images

To create synthetic test images, run:

```bash
python test_grain_counter.py --create-samples
```

This will generate:
- `sample_few_grains.jpg` - 3 well-separated grains
- `sample_grid_grains.jpg` - 25 grains in a grid pattern
- `sample_touching_grains.jpg` - 3 touching grains (tests separation)
- `sample_various_sizes.jpg` - 5 grains of different sizes

## Using Your Own Images

You can add your own grain images to this directory. For best results:

1. **Background**: Use a high-contrast, uniform background
   - Black for light-colored grains (rice, wheat)
   - White for dark-colored grains

2. **Lighting**: Even, diffuse lighting without harsh shadows

3. **Camera Position**: Directly above the grains (90° angle)

4. **Grain Arrangement**: Single layer, minimize overlapping

5. **Format**: JPG, PNG, BMP, or TIFF

## Processing Samples

### Single Image
```bash
python grain_counter.py samples/your_image.jpg
```

### All Images in Directory
```bash
python batch_processor.py samples/
```

Results will be saved to `samples/results/` directory.

## Example Results

After processing, you'll get:
- Annotated images showing detected grains
- Count and statistics for each image
- CSV file with aggregated results

