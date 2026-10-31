from PIL import Image
import numpy as np

im = Image.open('scratch/crop_at_3_pm.png')
arr = np.array(im)

dark = (arr[:, :, 0] < 120) & (arr[:, :, 1] < 120) & (arr[:, :, 2] < 120)
print('Total dark pixels in crop:', dark.sum())

# Let's inspect columns with dark pixels
col_sums = dark.sum(axis=0)
for x in range(len(col_sums)):
    if col_sums[x] > 0:
        print(f'x={x}: {col_sums[x]} dark pixels')
