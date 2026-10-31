import http.server
import socketserver
import threading
import time
import sys
import os
import base64
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

httpd = ReusableTCPServer(('127.0.0.1', 0), http.server.SimpleHTTPRequestHandler)
PORT = httpd.server_address[1]
server_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
server_thread.start()
print(f'Test server started on port {PORT}')
time.sleep(0.4)

# Minimal 1-second silent MP3 base64 (MPEG-1 Layer 3, 128kbps, 44.1kHz, mono/stereo silent frames)
SILENT_MP3_B64 = (
    "//PAxAAAAAAAAAAAAAU0FNUEwAAAAAAAAAAAABAAAAAwAAAAAAAAAAAAD/88DEAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
)
audio_dir = "assets/audio"
audio_file = os.path.join(audio_dir, "young-and-beautiful.mp3")

# Ensure audio directory exists
os.makedirs(audio_dir, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe', headless=True)
    page = browser.new_page(viewport={'width': 1280, 'height': 850})
    page.goto(f'http://localhost:{PORT}/index.html')
    page.wait_for_load_state('networkidle')

    print("\n--- 1. Testing Music Controller Elements in DOM (Without Audio File) ---")
    audio_elem = page.locator("#bgMusic")
    assert audio_elem.count() == 1, "audio element #bgMusic missing"
    src = page.evaluate("document.getElementById('bgMusic').getAttribute('src')")
    assert src == "assets/audio/young-and-beautiful.mp3", f"Expected src 'assets/audio/young-and-beautiful.mp3', got '{src}'"

    loop = page.evaluate("document.getElementById('bgMusic').loop")
    assert loop == True, "Audio loop property is not true"

    vol = page.evaluate("document.getElementById('bgMusic').volume")
    assert round(vol, 2) == 0.30, f"Expected default volume 0.30 (30%), got {vol}"
    print(f"  [PASS] Audio element verified: src={src}, loop={loop}, volume={vol}")

    btn = page.locator("#musicToggleBtn")
    assert btn.count() == 1, "#musicToggleBtn missing"
    assert btn.is_visible(), "#musicToggleBtn is not visible"
    aria_pressed = btn.get_attribute("aria-pressed")
    assert aria_pressed == "false", f"Expected aria-pressed='false' initially, got {aria_pressed}"
    assert "is-playing" not in btn.get_attribute("class"), "Button should NOT claim playing when audio is absent"
    print("  [PASS] Music button initially in paused/ready state without claiming playing")

    # Click invitation scroll open
    page.click("#scrollTrigger")
    page.wait_for_timeout(1200)

    # Without file, button should gracefully remain not playing
    assert "is-playing" not in btn.get_attribute("class"), "Button should NOT claim playing when audio file is missing"
    print("  [PASS] Graceful fallback verified when audio file is not yet uploaded")

    print("\n--- 2. Testing Music Playback with Valid Audio File ---")
    # Write a test audio file to verify actual play/pause/glow/loop functionality
    # Minimal valid mp3 frame:
    # A standard minimal silent MP3 file:
    minimal_mp3_bytes = bytes.fromhex(
        "fffb9064000000000000000000000000000000000000000000000000000000000000"
        "00000000000000000000000000000000000000000000000000000000000000000000"
        "00000000000000000000000000000000000000000000000000000000000000000000"
        "00000000000000000000000000000000000000000000000000000000000000000000"
    ) * 8
    with open(audio_file, "wb") as f:
        f.write(minimal_mp3_bytes)
    print("  Created temporary test audio file at assets/audio/young-and-beautiful.mp3")

    # Reload page with audio file present
    page.reload()
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(300)

    # Click to open invitation and start music
    print("  Opening invitation scroll...")
    page.click("#scrollTrigger")
    page.wait_for_timeout(1400)

    # Check button state and glow
    btn = page.locator("#musicToggleBtn")
    # Wait for play event
    page.wait_for_timeout(400)
    
    # Trigger play if browser required direct button tap
    is_playing_dom = page.evaluate("!document.getElementById('bgMusic').paused")
    if not is_playing_dom:
        btn.click()
        page.wait_for_timeout(300)

    is_playing_dom = page.evaluate("!document.getElementById('bgMusic').paused")
    assert is_playing_dom == True, "Audio failed to play"
    assert "is-playing" in btn.get_attribute("class"), "Button missing .is-playing class while playing"
    assert btn.get_attribute("aria-pressed") == "true", "Button missing aria-pressed='true' while playing"
    vol = page.evaluate("document.getElementById('bgMusic').volume")
    assert round(vol, 2) == 0.30, f"Volume should remain 30%, got {vol}"
    print("  [PASS] Music successfully started playing with .is-playing and aria-pressed='true'")

    # Capture screenshot of glowing button
    page.screenshot(path="scratch/music_button_playing_glow.png")
    print("  [PASS] Captured screenshot of glowing music button")

    # Test Pause via button click
    print("  Testing Pause via toggle button...")
    btn.click()
    page.wait_for_timeout(300)
    is_paused_dom = page.evaluate("document.getElementById('bgMusic').paused")
    assert is_paused_dom == True, "Audio failed to pause"
    assert "is-playing" not in btn.get_attribute("class"), "Button should not have .is-playing when paused"
    assert btn.get_attribute("aria-pressed") == "false", "Button missing aria-pressed='false' when paused"
    print("  [PASS] Music paused successfully via toggle button")

    # Test Resume via button click
    print("  Testing Resume via toggle button...")
    btn.click()
    page.wait_for_timeout(300)
    assert page.evaluate("!document.getElementById('bgMusic').paused") == True, "Audio failed to resume"
    assert "is-playing" in btn.get_attribute("class"), "Button missing .is-playing after resume"
    print("  [PASS] Music resumed successfully via toggle button")

    # Test smooth playback during scrolling
    print("  Testing playback during page scroll...")
    page.locator("#calendarSection").scroll_into_view_if_needed()
    page.wait_for_timeout(300)
    page.locator("#attireSection").scroll_into_view_if_needed()
    page.wait_for_timeout(300)
    page.locator("#rsvpSection").scroll_into_view_if_needed()
    page.wait_for_timeout(300)
    assert page.evaluate("!document.getElementById('bgMusic').paused") == True, "Audio stopped during scroll!"
    print("  [PASS] Music continued playing smoothly through scrolling all sections")

    # Test rolling up the scroll (close invitation) pauses music
    print("  Testing rolling up scroll (close invitation)...")
    page.locator("#btnReplay").scroll_into_view_if_needed()
    page.click("#btnReplay")
    page.wait_for_timeout(600)
    assert page.evaluate("document.getElementById('bgMusic').paused") == True, "Audio should pause when scroll is closed"
    print("  [PASS] Music paused when invitation was rolled up")

    # Reopening the scroll plays music again
    print("  Testing reopening invitation...")
    page.click("#scrollTrigger")
    page.wait_for_timeout(800)
    assert page.evaluate("!document.getElementById('bgMusic').paused") == True, "Audio should resume when reopening invitation"
    print("  [PASS] Music resumed when reopening invitation")

    # Clean up test audio file
    if os.path.exists(audio_file):
        os.remove(audio_file)
        print("  Removed temporary test audio file to keep workspace clean for user's official file")

    browser.close()
    httpd.shutdown()
    print("\n=======================================================")
    print("ALL BACKGROUND MUSIC CHECKS PASSED SUCCESSFULLY!")
    print("=======================================================")
