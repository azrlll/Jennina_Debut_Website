with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

old_block = """      <audio id="bgMusic" preload="auto" autoplay loop src="assets/audio/young-and-beautiful.mp3">
        <source src="assets/audio/young-and-beautiful.mp3" type="audio/mpeg">
        <source src="assets/audio/young-and-beautiful.mp3.mp3" type="audio/mpeg">
      </audio>
      <button type="button" 
              class="royal-music-btn" 
              id="musicToggleBtn" 
              aria-label="Play background music: Young and Beautiful by Lana Del Rey" 
              aria-pressed="false"
              title="Play background music (Young and Beautiful by Lana Del Rey)">"""

new_block = """      <audio id="bgMusic" preload="auto" autoplay loop src="assets/audio/swan-lake.mp3">
        <source src="assets/audio/swan-lake.mp3" type="audio/mpeg">
      </audio>
      <button type="button" 
              class="royal-music-btn" 
              id="musicToggleBtn" 
              aria-label="Play background music: Swan Lake (Swan Theme) by Tchaikovsky" 
              aria-pressed="false"
              title="Play background music (Swan Lake - Swan Theme)">"""

# Normalize CRLF
if old_block.replace('\r\n', '\n') in text.replace('\r\n', '\n'):
    text = text.replace('\r\n', '\n')
    text = text.replace(old_block.replace('\r\n', '\n'), new_block.replace('\r\n', '\n'))
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(text)
    print("index.html updated successfully!")
else:
    print("old_block not found in index.html!")
