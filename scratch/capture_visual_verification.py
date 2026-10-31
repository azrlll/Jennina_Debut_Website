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

artifact_dir = r"C:\Users\KEVIN CHRISTOPHER\.gemini\antigravity\brain\b4e57cab-2651-486a-a820-1d9d96787cfc"

with sync_playwright() as p:
    # Desktop
    browser = p.chromium.launch(executable_path=CHROME_PATH, headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(f"http://127.0.0.1:{port}/index.html", wait_until="networkidle")

    # Open Invitation
    page.click("#scrollTrigger")
    page.wait_for_timeout(1500)

    # Scroll directly to Part B: For the Guests
    guests_subpart = page.locator("#attirePartGuests")
    guests_subpart.scroll_into_view_if_needed()
    page.wait_for_timeout(1000)

    # Screenshot 1: Desktop Guests Default View
    guests_subpart.screenshot(path=f"{artifact_dir}/desktop_guests_updated_default.png")
    print("Desktop default screenshot captured.")

    # Swatch tests
    swatches = page.locator("#swatchesGuests .color-swatch-item")
    
    # Click Khaki (outfit 0)
    page.locator("#swatchesGuests .color-swatch-item:has-text('Khaki')").click()
    page.wait_for_timeout(400)
    guests_subpart.screenshot(path=f"{artifact_dir}/desktop_guests_khaki_highlighted.png")
    print("Khaki highlight captured.")

    # Click Ivory (outfit 1 & 4)
    page.locator("#swatchesGuests .color-swatch-item:has-text('Ivory')").click()
    page.wait_for_timeout(400)
    guests_subpart.screenshot(path=f"{artifact_dir}/desktop_guests_ivory_highlighted.png")
    print("Ivory highlight captured.")

    # Click Mustard Yellow (outfit 2)
    page.locator("#swatchesGuests .color-swatch-item:has-text('Mustard Yellow')").click()
    page.wait_for_timeout(400)
    guests_subpart.screenshot(path=f"{artifact_dir}/desktop_guests_mustard_highlighted.png")
    print("Mustard Yellow highlight captured.")

    browser.close()

    # Mobile
    browser_mob = p.chromium.launch(executable_path=CHROME_PATH, headless=True)
    page_mob = browser_mob.new_page(viewport={"width": 390, "height": 844})
    page_mob.goto(f"http://127.0.0.1:{port}/index.html", wait_until="networkidle")

    page_mob.click("#scrollTrigger")
    page_mob.wait_for_timeout(1500)

    mob_guests = page_mob.locator("#attirePartGuests")
    mob_guests.scroll_into_view_if_needed()
    page_mob.wait_for_timeout(1000)

    mob_guests.screenshot(path=f"{artifact_dir}/mobile_guests_updated_default.png")
    print("Mobile default screenshot captured.")

    browser_mob.close()

httpd.shutdown()
print("All visual verification screenshots captured successfully.")
