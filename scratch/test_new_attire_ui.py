import sys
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
t = threading.Thread(target=httpd.serve_forever)
t.daemon = True
t.start()
print(f"Test server started at port {port}")

with sync_playwright() as p:
    # 1. Desktop Test
    browser = p.chromium.launch(executable_path=CHROME_PATH, headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(f"http://127.0.0.1:{port}/index.html", wait_until="networkidle")

    # Open the invitation
    open_btn = page.locator("#openInvitationBtn")
    if open_btn.is_visible():
        open_btn.click()
        page.wait_for_timeout(2000)

    # Scroll to Attire section
    attire = page.locator("#attireSection")
    attire.scroll_into_view_if_needed()
    page.wait_for_timeout(1000)

    # Take screenshot of Attire section on Desktop
    page.screenshot(path="scratch/desktop_attire_updated.png")
    print("Desktop screenshot saved.")

    # Test clicking Khaki
    page.locator("#swatchesGuests .color-swatch-item:has-text('Khaki')").click()
    page.wait_for_timeout(500)
    page.screenshot(path="scratch/desktop_khaki_highlighted.png")
    print("Khaki highlight screenshot saved.")

    # Click Ivory
    page.locator("#swatchesGuests .color-swatch-item:has-text('Ivory')").click()
    page.wait_for_timeout(500)
    page.screenshot(path="scratch/desktop_ivory_highlighted.png")
    print("Ivory highlight screenshot saved.")

    # Click Mustard Yellow
    page.locator("#swatchesGuests .color-swatch-item:has-text('Mustard Yellow')").click()
    page.wait_for_timeout(500)
    page.screenshot(path="scratch/desktop_mustard_highlighted.png")
    print("Mustard Yellow highlight screenshot saved.")

    browser.close()

    # 2. Mobile Test (390x844)
    browser_mob = p.chromium.launch(executable_path=CHROME_PATH, headless=True)
    page_mob = browser_mob.new_page(viewport={"width": 390, "height": 844})
    page_mob.goto(f"http://127.0.0.1:{port}/index.html", wait_until="networkidle")

    open_btn_mob = page_mob.locator("#openInvitationBtn")
    if open_btn_mob.is_visible():
        open_btn_mob.click()
        page_mob.wait_for_timeout(2000)

    attire_mob = page_mob.locator("#attireSection")
    attire_mob.scroll_into_view_if_needed()
    page_mob.wait_for_timeout(1000)

    # Scroll specifically to For the Guests
    page_mob.locator("#attirePartGuests").scroll_into_view_if_needed()
    page_mob.wait_for_timeout(500)
    page_mob.screenshot(path="scratch/mobile_guests_updated.png")
    print("Mobile guests screenshot saved.")

    browser_mob.close()

httpd.shutdown()
print("All screenshots captured successfully.")
