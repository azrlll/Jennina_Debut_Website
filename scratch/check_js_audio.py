with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

import re
matches = [m.start() for m in re.finditer(r'bgMusic|musicToggleBtn|music', js, re.I)]
for m in matches[:10]:
    print(js[max(0, m-50):min(len(js), m+300)])
    print("="*40)
