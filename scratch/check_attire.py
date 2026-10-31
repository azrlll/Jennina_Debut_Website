import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'attire', text, re.I)]
for i, m in enumerate(matches):
    print(f"--- MATCH {i} ---")
    start = max(0, m - 100)
    end = min(len(text), m + 1000)
    print(text[start:end])
