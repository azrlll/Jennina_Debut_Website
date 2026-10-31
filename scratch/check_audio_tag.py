with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re
pos = html.find('<audio')
print(html[pos:pos+500])
