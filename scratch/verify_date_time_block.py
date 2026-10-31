from PIL import Image

im = Image.open('assets/images/jennina-official-invitation.png')
crop_date = im.crop((380, 980, 860, 1220))
crop_date.save('scratch/date_box_verified_4_pm.png')
print('Saved scratch/date_box_verified_4_pm.png!')
