import http.server
import socketserver
import threading
import time
import sys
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
    # -------------------------------------------------------------------------
    # Scenario A: Browser environment permitting autoplay
    # -------------------------------------------------------------------------
    print("\n--- Scenario A: Immediate Autoplay On Website Load (Permitted Policy) ---")
    browser_auto = p.chromium.launch(
        executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',
        headless=True,
        args=['--autoplay-policy=no-user-gesture-required']
    )
    page_auto = browser_auto.new_page(viewport={'width': 1280, 'height': 850})
    page_auto.goto(f'http://localhost:{PORT}/index.html')
    page_auto.wait_for_load_state('networkidle')
    page_auto.wait_for_timeout(800)

    # Verify music is ALREADY playing right on the opening closed-scroll screen!
    is_playing_initial = page_auto.evaluate("!document.getElementById('bgMusic').paused")
    current_time_initial = page_auto.evaluate("document.getElementById('bgMusic').currentTime")
    print(f"  On site load: playing={is_playing_initial}, currentTime={current_time_initial:.2f}s")
    assert is_playing_initial == True, "Music should autoplay immediately on site load when permitted by browser"
    assert current_time_initial > 0, "Music should have started playback"

    btn_auto = page_auto.locator("#musicToggleBtn")
    assert "is-playing" in btn_auto.get_attribute("class"), "Music button should have .is-playing on autoplay"
    assert btn_auto.get_attribute("aria-pressed") == "true", "Button should have aria-pressed='true'"
    print("  [PASS] Music successfully autoplays immediately on website open!")

    page_auto.screenshot(path="scratch/autoplay_on_site_open.png")
    browser_auto.close()

    # -------------------------------------------------------------------------
    # Scenario B: Browser environment with strict user-gesture policy
    # -------------------------------------------------------------------------
    print("\n--- Scenario B: Strict Autoplay Policy -> Plays on Very First User Interaction ---")
    browser_strict = p.chromium.launch(
        executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',
        headless=True
    )
    page_strict = browser_strict.new_page(viewport={'width': 1280, 'height': 850})
    page_strict.goto(f'http://localhost:{PORT}/index.html')
    page_strict.wait_for_load_state('networkidle')
    page_strict.wait_for_timeout(500)

    # Tap anywhere on the document (first user touch/click on the website)
    print("  Interacting with the page (first visitor click anywhere)...")
    page_strict.click("body")
    page_strict.wait_for_timeout(500)

    is_playing_strict = page_strict.evaluate("!document.getElementById('bgMusic').paused")
    print(f"  After first interaction: playing={is_playing_strict}")
    assert is_playing_strict == True, "Music should start playing upon the visitor's first interaction"

    btn_strict = page_strict.locator("#musicToggleBtn")
    assert "is-playing" in btn_strict.get_attribute("class"), "Button should show .is-playing after interaction"
    assert btn_strict.get_attribute("aria-pressed") == "true", "Button should show aria-pressed='true'"
    print("  [PASS] Music immediately starts playing on the very first touch/click!")

    browser_strict.close()
    httpd.shutdown()
    print("\n=======================================================")
    print("AUTOPLAY BEHAVIOR FULLY TESTED AND VERIFIED 100%!")
    print("=======================================================")
