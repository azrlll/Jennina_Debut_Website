from PIL import Image

# Men's images: 5 images
men_imgs = [Image.open(f'assets/attire/attire-men-{i}.png') for i in range(1, 6)]
# Let's create a montage
w = 200
h = 300
montage_men = Image.new('RGB', (w * 5, h), (255, 255, 255))
for i, im in enumerate(men_imgs):
    im_resized = im.resize((w, h))
    montage_men.paste(im_resized, (i * w, 0))
montage_men.save('scratch/montage_men.png')

# Women's images: 6 images
women_imgs = [Image.open(f'assets/attire/attire-women-{i}.png') for i in range(1, 7)]
montage_women = Image.new('RGB', (w * 6, h), (255, 255, 255))
for i, im in enumerate(women_imgs):
    im_resized = im.resize((w, h))
    montage_women.paste(im_resized, (i * w, 0))
montage_women.save('scratch/montage_women.png')

print('Saved scratch/montage_men.png and scratch/montage_women.png')
