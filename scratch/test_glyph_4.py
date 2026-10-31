from PIL import Image, ImageDraw, ImageFont
import numpy as np

for size in [28, 29, 30]:
    font = ImageFont.truetype('assets/fonts/font_4.woff2', size)
    mask = Image.new('L', (40, 40), 0)
    draw = ImageDraw.Draw(mask)
    draw.text((0, 0), "4", font=font, fill=255)
    
    arr = np.array(mask)
    y_idx, x_idx = np.where(arr > 0)
    print(f"Font size {size}: width={x_idx.max() - x_idx.min() + 1}, height={y_idx.max() - y_idx.min() + 1}")
