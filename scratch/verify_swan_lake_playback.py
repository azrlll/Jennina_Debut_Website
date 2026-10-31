import time
import socketserver
from http.server import SimpleHTTPRequestHandler
import threading
from playwright.sync_api import sync_playwright

CHROME_PATH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

class ThreadedHTTPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True
    allow_reuse_address = True

httpd = ThreadedHTTPServer(('127.0.0.1', 0), SimpleHTTPRequestHandler)
port = httpd.server_address[1]
t = threading.Thread(target=httpd.serve_forever, daemon=True)
t.start()

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=CHROME_PATH, 
        headless=True,
        args=["--autoplay-policy=no-user-gesture-required"]
    )
    page = browser.new_page(viewport={"width": 1280, "height": 850})
    page.goto(f"http://127.0.0.1:{port}/index.html", wait_until="networkidle")

    # Click to open scroll
    page.click("#scrollTrigger")
    page.wait_for_timeout(1000)

    # Verify audio state
    audio_info = page.evaluate("""() => {
        const a = document.getElementById('bgMusic');
        const btn = document.getElementById('musicToggleBtn');
        return {
            src: a.currentSrc,
            paused: a.paused,
            volume: a.volume,
            loop: a.loop,
            currentTime: a.currentTime,
            btnClass: btn.className,
            btnTitle: btn.getAttribute('title')
        };
    }""")
    print("Audio playback info after opening:", audio_info)

    assert "swan-lake.mp3" in audio_info['src'], "Audio currentSrc mismatch"
    assert audio_info['paused'] == False, "Audio is not playing!"
    assert round(audio_info['volume'], 2) == 0.30, "Audio volume is not 30%"
    assert audio_info['loop'] == True, "Audio loop is not True"
    assert "is-playing" in audio_info['btnClass'], "Button missing is-playing class"
    assert "Swan Lake" in audio_info['btnTitle'], "Button title missing Swan Lake"

    # Click button to pause
    page.click("#musicToggleBtn")
    page.wait_for_timeout(300)
    paused_state = page.evaluate("""() => {
        const a = document.getElementById('bgMusic');
        const btn = document.getElementById('musicToggleBtn');
        return {
            paused: a.paused,
            btnClass: btn.className,
            btnTitle: btn.getAttribute('title')
        };
    }""")
    print("Audio state after toggle pause:", paused_state)
    assert paused_state['paused'] == True, "Audio should be paused!"
    assert "is-playing" not in paused_state['btnClass'], "Button should not have is-playing class when paused"

    # Click button to resume
    page.click("#musicToggleBtn")
    page.wait_for_timeout(300)
    resumed_state = page.evaluate("""() => {
        const a = document.getElementById('bgMusic');
        const btn = document.getElementById('musicToggleBtn');
        return {
            paused: a.paused,
            btnClass: btn.className,
            btnTitle: btn.getAttribute('title')
        };
    }""")
    print("Audio state after toggle resume:", resumed_state)
    assert resumed_state['paused'] == False, "Audio should have resumed playing!"
    assert "is-playing" in resumed_state['btnClass'], "Button should have is-playing class when resumed"

    browser.close()

httpd.shutdown()
print("All Swan Lake playback and toggle checks PASSED 100%!")
