import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

im = Image.open('scratch/crop_at_3_pm.png').convert('RGB')
arr = np.array(im)

# Mask for digit 3 (x in 56..74, y in 12..38)
dark = (arr[:, :, 0] < 150) & (arr[:, :, 1] < 150) & (arr[:, :, 2] < 150)
mask_3 = np.zeros(arr.shape[:2], dtype=np.uint8)
mask_3[12:38, 56:74] = dark[12:38, 56:74] * 255

# Dilate by 2px
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
mask_dilated = cv2.dilate(mask_3, kernel, iterations=2)

# Inpaint
inpainted = cv2.inpaint(arr, mask_dilated, 3, cv2.INPAINT_TELEA)
im_clean = Image.fromarray(inpainted)

# Render 4 with Cinzel-Bold size 29
font = ImageFont.truetype('assets/fonts/font_4.woff2', 29)
mask_4 = Image.new('L', (40, 40), 0)
draw_4 = ImageDraw.Draw(mask_4)
draw_4.text((0, 0), "4", font=font, fill=255)

m_arr = np.array(mask_4)
my, mx = np.where(m_arr > 0)
tight_4 = mask_4.crop((mx.min(), my.min(), mx.max() + 1, my.max() + 1))
print(f"tight_4 size: {tight_4.size}")

glyph_color = Image.new('RGB', tight_4.size, (59, 82, 53))
# Paste at x=57, y=15
im_clean.paste(glyph_color, (57, 15), tight_4)
im_clean.save('scratch/crop_at_4_pm_test.png')
print("Saved scratch/crop_at_4_pm_test.png!")
