from PIL import Image

f3 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054829_2370d309.jpg"
im3 = Image.open(f3)

# Search for mustard yellow shirt pixels (RGB around (200..230, 140..170, 30..70))
shirt_xs = []
for y in range(200, 400, 5):
    for x in range(100, 650, 5):
        r, g, b = im3.getpixel((x, y))
        if r > 160 and g > 100 and b < 80:
            shirt_xs.append(x)

if shirt_xs:
    min_x = min(shirt_xs)
    max_x = max(shirt_xs)
    center_x = (min_x + max_x) / 2
    print(f"Shirt bounds: min_x={min_x}, max_x={max_x}, center_x={center_x:.1f}")
    print(f"Image width = {im3.width}, center = {im3.width / 2}")
