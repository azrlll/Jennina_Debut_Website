from PIL import Image

f1 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054789_c19c0934.jpg"
f2 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054823_689ec2b0.jpg"
f3 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054829_2370d309.jpg"

im1 = Image.open(f1)
im2 = Image.open(f2)
im3 = Image.open(f3)

# Let's check target dimensions: (398, 564)
# What happens if we fit/crop or pad or center-crop to 398x564 (aspect ratio 398/564 = 0.70567)?
# Or should we maintain the full outfit without cutting off the head or feet?
# In im1 (681, 1024): the mannequin has head at y=60, feet at y=980.
# In im2 (576, 1024): the man has head at y=80, cut off at thighs y=980.
# In im3 (736, 981): the man has head at y=40, feet at y=960.

print("Target ratio: 398 / 564 =", 398/564)
print("im1 ratio:", im1.width / im1.height)
print("im2 ratio:", im2.width / im2.height)
print("im3 ratio:", im3.width / im3.height)
