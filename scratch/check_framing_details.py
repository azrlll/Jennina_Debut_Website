from PIL import Image

f1 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054789_c19c0934.jpg"
f2 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054823_689ec2b0.jpg"
f3 = "C:/Users/KEVIN CHRISTOPHER/.gemini/antigravity/brain/b4e57cab-2651-486a-a820-1d9d96787cfc/.user_uploaded/media_1793469054829_2370d309.jpg"

im1 = Image.open(f1)
im2 = Image.open(f2)
im3 = Image.open(f3)

# In im1 (681, 1024):
# Wooden neck finial top is around y=60.
# Shoes bottom is around y=980.
# If we do not crop height at all, but instead letterbox or pad to ratio 0.70567:
# Width needed for height 1024: 1024 * (398/564) = 722.6.
# Original width is 681.
# Difference is 722.6 - 681 = 41.6 pixels (about 21px on left and 21px on right!).
# Or if we crop height: 1024 - 965 = 59px.
# If we crop 30px top and 29px bottom:
# Does 30px top cut the finial? Finial is at y=60, so y=30 still has 30px headroom!
# Shoes are at y=980, so 1024 - 29 = 995, so shoes are completely intact!

# In im2 (576, 1024):
# Head of man: hair starts at y=75.
# In im2, what is at the bottom? The photo ends at his calves / lower shins!
# If we crop from y=40 to y=856, where does it end?
# Let's check what is at y=856 vs y=1024:
# At y=856: mid-shin / pants.
# At y=1024: lower shin / pants (no shoes exist in original photo anyway!).
# So cropping y=20 to y=836 or y=40 to y=856 shows full head, shoulders, knit polo, hands, waistband, and pleated trousers down to mid-shin!

# In im3 (736, 981):
# Man with sunglasses:
# Hair starts around y=40.
# Loafers / feet end around y=965.
# Width: 736. For height 981, target width is 692.
# 736 - 692 = 44px crop from sides (22px left, 22px right).
# Subject is centered, so 22px from left and 22px from right removes some background wall/foliage, keeping 100% of the man, sunglasses, polo, pants, and loafers!
print("Analysis complete.")
