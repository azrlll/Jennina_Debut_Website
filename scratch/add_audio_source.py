with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

target = """      <audio id="bgMusic" preload="auto" loop src="assets/audio/young-and-beautiful.mp3">
        <source src="assets/audio/young-and-beautiful.mp3" type="audio/mpeg">
      </audio>"""

repl = """      <audio id="bgMusic" preload="auto" loop src="assets/audio/young-and-beautiful.mp3">
        <source src="assets/audio/young-and-beautiful.mp3" type="audio/mpeg">
        <source src="assets/audio/young-and-beautiful.mp3.mp3" type="audio/mpeg">
      </audio>"""

c_norm = c.replace('\r\n', '\n')
if target in c_norm:
    c_norm = c_norm.replace(target, repl, 1)
    with open('index.html', 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(c_norm)
    print("index.html successfully updated with fallback audio source")
else:
    print("Target not found")
