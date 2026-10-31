from PIL import Image

f1 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054789_c19c0934.jpg"
f2 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054823_689ec2b0.jpg"
f3 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054829_2370d309.jpg"

im1 = Image.open(f1)
im2 = Image.open(f2)
im3 = Image.open(f3)

# Target aspect ratio: 398 / 564 = 0.70567
target_ratio = 398 / 564

print(f"Target ratio: {target_ratio:.4f}")

# For im1: (681, 1024), AR = 0.665.
# If we keep width=681, height needed for 0.70567 = 681 / target_ratio = 965.
# 1024 - 965 = 59 pixels excess height.
# Or if we keep height=1024, width needed = 1024 * target_ratio = 722.6 (would need 41px padding or we crop 59px from height).
# Where is the subject in im1?
# Let's inspect im1 top and bottom.

# For im2: (576, 1024), AR = 0.5625.
# If we keep width=576, height needed = 576 / target_ratio = 816.2.
# 1024 - 816 = 208 pixels excess height.
# Let's check where the person is in im2 (top of hair to bottom of pants).

# For im3: (736, 981), AR = 0.750.
# If we keep height=981, width needed = 981 * target_ratio = 692.
# 736 - 692 = 44 pixels excess width (22px each side).
# Let's check where the subject is in im3.
