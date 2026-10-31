from PIL import Image

f2 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054823_689ec2b0.jpg"
im2 = Image.open(f2)

# Find top of head: search for dark pixels (hair) in central x region [200, 350]
top_hair_y = None
for y in range(0, 300):
    for x in range(200, 350):
        r, g, b = im2.getpixel((x, y))
        # Hair is very dark: r, g, b < 40
        if r < 40 and g < 40 and b < 40:
            top_hair_y = y
            break
    if top_hair_y is not None:
        break

print("Top hair y in im2:", top_hair_y)
