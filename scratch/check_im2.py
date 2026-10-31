from PIL import Image

f2 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054823_689ec2b0.jpg"
im2 = Image.open(f2)
print("im2 size:", im2.size)

# Let's save a thumbnail of im2 and im1 and im3 with bounding boxes or grid to inspect
# Also let's check what is at y=0..100 and y=900..1024
print("Top 10 pixels sample:", [im2.getpixel((288, y)) for y in range(0, 100, 10)])
print("Bottom 10 pixels sample:", [im2.getpixel((288, y)) for y in range(924, 1024, 10)])
