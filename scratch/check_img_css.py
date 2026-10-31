with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
matches = [m.start() for m in re.finditer(r'\.photo-frame-inner\s+img|\.attire-photo-card\s+img', css)]
for m in matches:
    print(css[max(0, m-20):min(len(css), m+200)])
    print("="*40)
