with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

pos = css.find('.attire-outfit-img')
print(css[pos:pos+500])
