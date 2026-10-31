from PIL import Image

f1 = "scratch/crop1_a.png"
f2 = "scratch/crop2_a.png"
f3 = "scratch/crop3_a.png"
old4 = "assets/attire/attire-women-4.png"
old5 = "assets/attire/attire-women-5.png"
old6 = "assets/attire/attire-women-6.png"

# Create a montage of 6 images (width 398*6 = 2388, height 564)
montage = Image.new("RGB", (398 * 6, 564), "#FAF3E0")
montage.paste(Image.open(f1), (0, 0))
montage.paste(Image.open(f2), (398, 0))
montage.paste(Image.open(f3), (398*2, 0))
montage.paste(Image.open(old4).resize((398, 564)), (398*3, 0))
montage.paste(Image.open(old5).resize((398, 564)), (398*4, 0))
montage.paste(Image.open(old6).resize((398, 564)), (398*5, 0))

montage.save("scratch/guest_outfits_comparison.png")
print("Saved scratch/guest_outfits_comparison.png")
