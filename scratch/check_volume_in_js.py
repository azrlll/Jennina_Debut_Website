with open('js/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'volume', text, re.I)]
for i, m in enumerate(matches):
    print(f"Match {i}:")
    print(text[max(0, m-50):min(len(text), m+150)])
    print("="*40)
