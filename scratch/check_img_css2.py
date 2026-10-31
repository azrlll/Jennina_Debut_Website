with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
pos = css.find('.attire-photo-card')
print(css[pos:pos+1500])
