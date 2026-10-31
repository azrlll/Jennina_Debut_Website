with open('js/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Update comments and track description
text = text.replace(
    '// Play background music (Young and Beautiful by Lana Del Rey)',
    '// Play background music (Swan Lake - Swan Theme by Tchaikovsky)'
)
text = text.replace(
    'Track: "Young and Beautiful" by Lana Del Rey\n     Path: assets/audio/young-and-beautiful.mp3',
    'Track: "Swan Lake (Swan Theme)" by Pyotr Ilyich Tchaikovsky (performed by pianushko)\n     Path: assets/audio/swan-lake.mp3'
)

# 2. Update button title & aria-label
text = text.replace(
    "musicToggleBtn.setAttribute('title', 'Pause background music (Young and Beautiful by Lana Del Rey)');",
    "musicToggleBtn.setAttribute('title', 'Pause background music (Swan Lake - Swan Theme)');"
)
text = text.replace(
    "musicToggleBtn.setAttribute('aria-label', 'Pause background music (Young and Beautiful by Lana Del Rey)');",
    "musicToggleBtn.setAttribute('aria-label', 'Pause background music (Swan Lake - Swan Theme)');"
)
text = text.replace(
    "musicToggleBtn.setAttribute('title', 'Play background music (Young and Beautiful by Lana Del Rey)');",
    "musicToggleBtn.setAttribute('title', 'Play background music (Swan Lake - Swan Theme)');"
)
text = text.replace(
    "musicToggleBtn.setAttribute('aria-label', 'Play background music (Young and Beautiful by Lana Del Rey)');",
    "musicToggleBtn.setAttribute('aria-label', 'Play background music (Swan Lake - Swan Theme)');"
)

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(text)

print("js/main.js updated successfully!")
