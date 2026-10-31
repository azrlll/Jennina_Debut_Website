from PIL import Image
import numpy as np

im = Image.open('assets/images/jennina-official-invitation.png')
# Bounding box of AT 3 PM
crop = im.crop((700, 1070, 835, 1125))
crop.save('scratch/crop_at_3_pm.png')
print('Saved scratch/crop_at_3_pm.png with size:', crop.size)
