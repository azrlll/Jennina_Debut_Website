import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('js/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'galleryGuests|attire|swatchesGuests', text, re.I)]
for i, m in enumerate(matches[:10]):
    print(f"--- MATCH {i} ---")
    start = max(0, m - 50)
    end = min(len(text), m + 600)
    print(text[start:end])
