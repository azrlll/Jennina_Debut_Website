import sys
from PIL import Image

paths = [
    "assets/attire/attire-women-1.png",
    "assets/attire/attire-women-2.png",
    "assets/attire/attire-women-3.png",
    "assets/attire/attire-women-4.png",
    "assets/attire/attire-women-5.png",
    "assets/attire/attire-women-6.png"
]

for p in paths:
    try:
        im = Image.open(p)
        print(p, im.size, im.mode)
    except Exception as e:
        print(p, e)

screenshot_path = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469078870_809bd123.png"
im_screen = Image.open(screenshot_path)
print("screenshot:", im_screen.size)

for new_f in [
    "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054789_c19c0934.jpg",
    "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054823_689ec2b0.jpg",
    "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054829_2370d309.jpg"
]:
    im = Image.open(new_f)
    print("new image:", new_f.split('/')[-1], im.size, im.mode)
