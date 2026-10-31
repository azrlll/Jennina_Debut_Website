import http.server
import socketserver
import threading
import time
import sys
import os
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

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe', headless=True)
    page = browser.new_page(viewport={'width': 1280, 'height': 850})

    # Capture console errors
    console_errors = []
    page.on("pageerror", lambda err: console_errors.append(str(err)))

    page.goto(f'http://localhost:{PORT}/index.html')
    page.wait_for_load_state('networkidle')

    print("\n--- 1. Testing Music Elements & Attributes ---")
    # Verify <audio id="bgMusic">
    audio = page.locator("#bgMusic")
    assert audio.count() == 1, "audio element #bgMusic missing"
    src = page.evaluate("document.getElementById('bgMusic').getAttribute('src')")
    assert src == "assets/audio/young-and-beautiful.mp3", f"Expected src 'assets/audio/young-and-beautiful.mp3', got '{src}'"
    loop = page.evaluate("document.getElementById('bgMusic').loop")
    assert loop == True, "Audio loop must be true"
    vol = page.evaluate("document.getElementById('bgMusic').volume")
    assert round(vol, 2) == 0.30, f"Expected default volume 0.30 (30%), got {vol}"
    print("  [PASS] <audio> configured with src='assets/audio/young-and-beautiful.mp3', loop=true, volume=30%")

    # Verify #musicToggleBtn
    btn = page.locator("#musicToggleBtn")
    assert btn.count() == 1, "Music toggle button missing"
    assert btn.is_visible(), "Music toggle button is not visible"
    assert "royal-music-btn" in btn.get_attribute("class"), "Button missing royal-music-btn class"
    assert btn.get_attribute("aria-pressed") == "false", "aria-pressed should initially be false"
    assert "Young and Beautiful" in btn.get_attribute("title"), "Button title missing song name"
    
    # Check fixed bottom-right position
    btn_box = btn.bounding_box()
    viewport_w = 1280
    viewport_h = 850
    # Must be in bottom right quadrant
    assert btn_box['x'] > viewport_w * 0.8, f"Button x={btn_box['x']} not in bottom-right"
    assert btn_box['y'] > viewport_h * 0.8, f"Button y={btn_box['y']} not in bottom-right"
    print(f"  [PASS] Floating music toggle button positioned fixed in bottom-right ({btn_box['x']:.0f}, {btn_box['y']:.0f})")

    # Verify gold music icon inside
    icon = page.locator("#musicToggleBtn .music-icon-wrapper svg.music-icon-play")
    assert icon.count() == 1, "Gold music icon missing inside button"
    print("  [PASS] Gold music icon verified inside button")

    # Capture initial screenshot
    page.screenshot(path="scratch/desktop_music_button_initial.png")

    print("\n--- 2. Testing Scroll Opening & Music Trigger ---")
    page.click("#scrollTrigger")
    page.wait_for_timeout(1400)

    # Verify invitation opened successfully
    assert page.locator("body.invitation-open").count() == 1, "Invitation failed to open"
    # When audio file is not present, button should NOT claim music is playing
    assert "is-playing" not in btn.get_attribute("class"), "Button should NOT claim music is playing when file is absent"
    assert btn.get_attribute("aria-pressed") == "false", "aria-pressed should remain false when file is absent"
    print("  [PASS] Invitation opened cleanly; button properly does not claim playing when file is absent")

    print("\n--- 3. Testing Music Toggle Button Interaction ---")
    btn.click()
    page.wait_for_timeout(400)
    # Should not throw unhandled exception or break the page
    assert len(console_errors) == 0, f"Encountered unexpected page errors: {console_errors}"
    print("  [PASS] Toggle button handled click cleanly without page errors")

    print("\n--- 4. Testing Mobile Responsiveness ---")
    page.set_viewport_size({'width': 390, 'height': 844})
    page.wait_for_timeout(300)
    m_box = btn.bounding_box()
    assert m_box['width'] >= 44, f"Mobile touch target width {m_box['width']} < 44px"
    assert m_box['height'] >= 44, f"Mobile touch target height {m_box['height']} < 44px"
    assert m_box['x'] > 300, f"Button on mobile should be near right edge, got x={m_box['x']}"
    assert m_box['y'] > 700, f"Button on mobile should be near bottom edge, got y={m_box['y']}"
    page.screenshot(path="scratch/mobile_music_button.png")
    print("  [PASS] Mobile touch target size and bottom-right positioning verified")

    browser.close()
    httpd.shutdown()
    print("\n=======================================================")
    print("ALL MUSIC CONTROLS VERIFICATION TESTS PASSED 100%!")
    print("=======================================================")
