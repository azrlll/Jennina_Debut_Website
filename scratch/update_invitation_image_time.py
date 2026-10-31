import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Load existing invitation image
full_img = Image.open('assets/images/jennina-official-invitation.png').convert('RGB')

# Coordinates for AT 3 PM crop in full 1241x1756 image:
# Earlier we found crop at (700, 1070, 835, 1125)
x_base = 700
y_base = 1070
crop = full_img.crop((x_base, y_base, x_base + 135, y_base + 55))
arr = np.array(crop)

# Mask for digit 3 (x in 56..74, y in 12..38 relative to crop)
dark = (arr[:, :, 0] < 150) & (arr[:, :, 1] < 150) & (arr[:, :, 2] < 150)
mask_3 = np.zeros(arr.shape[:2], dtype=np.uint8)
mask_3[12:38, 56:74] = dark[12:38, 56:74] * 255

# Dilate by 2px
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
mask_dilated = cv2.dilate(mask_3, kernel, iterations=2)

# Inpaint digit 3
inpainted = cv2.inpaint(arr, mask_dilated, 3, cv2.INPAINT_TELEA)
im_clean = Image.fromarray(inpainted)

# Render digit 4 in Cinzel-Bold size 29
font = ImageFont.truetype('assets/fonts/font_4.woff2', 29)
mask_4 = Image.new('L', (40, 40), 0)
draw_4 = ImageDraw.Draw(mask_4)
draw_4.text((0, 0), "4", font=font, fill=255)

m_arr = np.array(mask_4)
my, mx = np.where(m_arr > 0)
tight_4 = mask_4.crop((mx.min(), my.min(), mx.max() + 1, my.max() + 1))

glyph_color = Image.new('RGB', tight_4.size, (59, 82, 53))
im_clean.paste(glyph_color, (57, 15), tight_4)

# Paste inpainted patch back into full image
full_img.paste(im_clean, (x_base, y_base))

# Save WebP and PNG
full_img.save('assets/images/jennina-official-invitation.webp', 'WEBP', quality=92)
full_img.save('assets/images/jennina-official-invitation.png', 'PNG')
print('Successfully updated jennina-official-invitation.webp and .png with AT 4 PM!')
