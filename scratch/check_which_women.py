from PIL import Image

# Let's inspect the layout of galleryGuests:
# In ATTIRE_CONFIG:
# colors:
# Ivory: [1, 4]
# Khaki: [0] -> attire-women-1 (index 0)
# Plum: [5] -> attire-women-6 (index 5)
# Brown: [4] -> attire-women-5 (index 4)
# Rust: [3] -> attire-women-4 (index 3)
# Mustard Yellow: [2] -> attire-women-3 (index 2)
# And Ivory matches [1, 4] -> attire-women-2 (index 1) and attire-women-5 (index 4)

# Let's verify what attire-women-1, 2, 3 are:
# attire-women-1: Khaki (woman in tan/khaki skirt suit)
# attire-women-2: Ivory (woman in ivory gown with hat in doorway)
# attire-women-3: Mustard Yellow (woman in yellow dress)

print("attire-women-1 is index 0: matches Khaki")
print("attire-women-2 is index 1: matches Ivory")
print("attire-women-3 is index 2: matches Mustard Yellow")
