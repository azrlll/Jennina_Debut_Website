from PIL import Image

f1 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054789_c19c0934.jpg"
im1 = Image.open(f1)

# Find top of finial:
top_finial_y = None
for y in range(0, 200):
    for x in range(300, 380):
        r, g, b = im1.getpixel((x, y))
        # Dark wood finial
        if r < 100 and g < 70 and b < 50:
            top_finial_y = y
            break
    if top_finial_y is not None:
        break

print("Top finial y in im1:", top_finial_y)

# Find bottom of shoes:
bottom_shoe_y = None
for y in range(1023, 850, -1):
    for x in range(200, 500):
        r, g, b = im1.getpixel((x, y))
        # Black shoes
        if r < 50 and g < 50 and b < 50:
            bottom_shoe_y = y
            break
    if bottom_shoe_y is not None:
        break

print("Bottom shoe y in im1:", bottom_shoe_y)
