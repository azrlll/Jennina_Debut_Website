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
    browser = p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe', headless=True)
    page = browser.new_page(viewport={'width': 1280, 'height': 850})
    page.goto(f'http://localhost:{PORT}/index.html')
    page.wait_for_load_state('networkidle')

    # Open Invitation
    page.click("#scrollTrigger")
    page.wait_for_timeout(1200)

    # Scroll to Attire Section
    attire = page.locator("#attireSection")
    attire.scroll_into_view_if_needed()
    page.wait_for_timeout(500)

    print("\n--- 1. Testing 18th Roses Color Selection ---")
    roses_swatches = page.locator("#swatchesRoses .color-swatch-item")
    assert roses_swatches.count() == 5, f"Expected 5 swatches, got {roses_swatches.count()}"

    # Click Navy Blue (index 0)
    print("Testing Navy Blue selection...")
    roses_swatches.nth(0).click()
    page.wait_for_timeout(300)

    # Check swatch selected state
    assert "swatch-selected" in roses_swatches.nth(0).get_attribute("class"), "Navy Blue swatch missing swatch-selected class"
    assert roses_swatches.nth(0).get_attribute("aria-pressed") == "true", "Navy Blue swatch aria-pressed != true"

    # Check galleryRoses has .has-active-filter
    gallery_roses = page.locator("#galleryRoses")
    assert "has-active-filter" in gallery_roses.get_attribute("class"), "galleryRoses missing has-active-filter class"

    # Card 0 highlighted, cards 1-4 dimmed
    cards_roses = page.locator("#galleryRoses .attire-photo-card")
    assert "card-highlighted" in cards_roses.nth(0).get_attribute("class"), "Men outfit 0 missing card-highlighted"
    assert "card-dimmed" not in cards_roses.nth(0).get_attribute("class"), "Men outfit 0 should not be dimmed"
    for i in range(1, 5):
        assert "card-dimmed" in cards_roses.nth(i).get_attribute("class"), f"Men outfit {i} missing card-dimmed"
        assert "card-highlighted" not in cards_roses.nth(i).get_attribute("class"), f"Men outfit {i} should not be highlighted"
    print("  [PASS] Navy Blue highlighted outfit 0 and dimmed outfits 1-4")

    # Click Navy Blue again to toggle off
    print("Testing toggle-off...")
    roses_swatches.nth(0).click()
    page.wait_for_timeout(300)
    assert "swatch-selected" not in roses_swatches.nth(0).get_attribute("class"), "Navy Blue should no longer have swatch-selected"
    assert "has-active-filter" not in gallery_roses.get_attribute("class"), "galleryRoses should no longer have has-active-filter"
    for i in range(5):
        assert "card-highlighted" not in cards_roses.nth(i).get_attribute("class"), f"Card {i} should not be highlighted"
        assert "card-dimmed" not in cards_roses.nth(i).get_attribute("class"), f"Card {i} should not be dimmed"
    print("  [PASS] Toggle-off cleared all highlighting and dimming")

    # Click Black (index 1) - multiple matches [2, 4]
    print("Testing Black selection (multiple matches)...")
    roses_swatches.nth(1).click()
    page.wait_for_timeout(300)
    assert "card-highlighted" in cards_roses.nth(2).get_attribute("class"), "Men outfit 2 missing card-highlighted for Black"
    assert "card-highlighted" in cards_roses.nth(4).get_attribute("class"), "Men outfit 4 missing card-highlighted for Black"
    assert "card-dimmed" in cards_roses.nth(0).get_attribute("class"), "Men outfit 0 should be dimmed"
    assert "card-dimmed" in cards_roses.nth(1).get_attribute("class"), "Men outfit 1 should be dimmed"
    assert "card-dimmed" in cards_roses.nth(3).get_attribute("class"), "Men outfit 3 should be dimmed"
    print("  [PASS] Black highlighted multiple outfits (2 and 4) and dimmed 0, 1, 3")

    # Click Dark Grey (index 4) - switches highlight
    print("Testing switching from Black to Dark Grey...")
    roses_swatches.nth(4).click()
    page.wait_for_timeout(300)
    assert "swatch-selected" not in roses_swatches.nth(1).get_attribute("class"), "Black swatch should not be selected anymore"
    assert "swatch-selected" in roses_swatches.nth(4).get_attribute("class"), "Dark Grey swatch should be selected"
    assert "card-highlighted" in cards_roses.nth(1).get_attribute("class"), "Men outfit 1 missing card-highlighted for Dark Grey"
    assert "card-highlighted" not in cards_roses.nth(2).get_attribute("class"), "Men outfit 2 should no longer be highlighted"
    assert "card-highlighted" not in cards_roses.nth(4).get_attribute("class"), "Men outfit 4 should no longer be highlighted"
    print("  [PASS] Switched highlight cleanly from Black to Dark Grey")

    # Capture visual screenshot of highlighted 18th Roses
    page.screenshot(path="scratch/roses_dark_grey_highlighted.png")

    print("\n--- 2. Testing The Guests Color Selection & Independence ---")
    guests_swatches = page.locator("#swatchesGuests .color-swatch-item")
    assert guests_swatches.count() == 6, f"Expected 6 swatches, got {guests_swatches.count()}"

    # Click Mustard Yellow (index 5) in Guests
    print("Testing Mustard Yellow selection in Guests...")
    guests_swatches.nth(5).click()
    page.wait_for_timeout(300)

    # Check Guests gallery
    gallery_guests = page.locator("#galleryGuests")
    assert "has-active-filter" in gallery_guests.get_attribute("class"), "galleryGuests missing has-active-filter class"
    cards_guests = page.locator("#galleryGuests .attire-photo-card")
    assert "card-highlighted" in cards_guests.nth(2).get_attribute("class"), "Women outfit 2 missing card-highlighted for Mustard Yellow"
    for i in [0, 1, 3, 4, 5]:
        assert "card-dimmed" in cards_guests.nth(i).get_attribute("class"), f"Women outfit {i} should be dimmed"

    # VERIFY INDEPENDENCE: Roses section MUST still have Dark Grey active!
    assert "swatch-selected" in roses_swatches.nth(4).get_attribute("class"), "Independence check: Dark Grey swatch in Roses lost selection!"
    assert "card-highlighted" in cards_roses.nth(1).get_attribute("class"), "Independence check: Men outfit 1 lost highlight!"
    print("  [PASS] Guests selection works and Roses selection remained completely independent!")

    # Click Ivory (index 0) in Guests - multiple matches [1, 4]
    print("Testing Ivory selection in Guests (multiple matches)...")
    guests_swatches.nth(0).click()
    page.wait_for_timeout(300)
    assert "card-highlighted" in cards_guests.nth(1).get_attribute("class"), "Women outfit 1 missing card-highlighted for Ivory"
    assert "card-highlighted" in cards_guests.nth(4).get_attribute("class"), "Women outfit 4 missing card-highlighted for Ivory"
    for i in [0, 2, 3, 5]:
        assert "card-dimmed" in cards_guests.nth(i).get_attribute("class"), f"Women outfit {i} should be dimmed"
    print("  [PASS] Ivory highlighted multiple outfits (1 and 4) in Guests")

    # Capture visual screenshot of highlighted Guests
    page.screenshot(path="scratch/guests_ivory_highlighted.png")

    print("\n--- 3. Testing Keyboard Interaction (Enter / Space) ---")
    # Reset guests
    guests_swatches.nth(0).click()
    page.wait_for_timeout(200)

    # Focus Plum (index 2) and press Enter
    guests_swatches.nth(2).focus()
    page.keyboard.press("Enter")
    page.wait_for_timeout(300)
    assert "swatch-selected" in guests_swatches.nth(2).get_attribute("class"), "Plum swatch missing swatch-selected after Enter key"
    assert "card-highlighted" in cards_guests.nth(5).get_attribute("class"), "Women outfit 5 missing highlight for Plum"

    # Press Space to toggle off
    page.keyboard.press("Space")
    page.wait_for_timeout(300)
    assert "swatch-selected" not in guests_swatches.nth(2).get_attribute("class"), "Plum swatch should toggle off after Space key"
    print("  [PASS] Keyboard Enter and Space trigger selection and toggle-off")

    print("\n--- 4. Testing Mobile Viewport (390x844) ---")
    mobile_context = browser.new_context(viewport={'width': 390, 'height': 844}, has_touch=True)
    m_page = mobile_context.new_page()
    m_page.goto(f'http://localhost:{PORT}/index.html')
    m_page.wait_for_load_state('networkidle')
    m_page.click("#scrollTrigger")
    m_page.wait_for_timeout(1000)

    m_attire = m_page.locator("#attireSection")
    m_attire.scroll_into_view_if_needed()
    m_page.wait_for_timeout(300)

    m_guests_swatches = m_page.locator("#swatchesGuests .color-swatch-item")
    m_cards_guests = m_page.locator("#galleryGuests .attire-photo-card")
    
    # Tap Rust swatch (index 4) on mobile
    m_guests_swatches.nth(4).tap()
    m_page.wait_for_timeout(300)
    assert "swatch-selected" in m_guests_swatches.nth(4).get_attribute("class"), "Rust swatch missing swatch-selected on mobile tap"
    assert "card-highlighted" in m_cards_guests.nth(3).get_attribute("class"), "Women outfit 3 missing highlight for Rust on mobile"
    m_page.screenshot(path="scratch/mobile_guests_rust_highlighted.png")
    print("  [PASS] Mobile tap and interaction verified")

    browser.close()
    httpd.shutdown()
    print("\n=======================================================")
    print("ALL ATTIRE COLOR SELECTION CHECKS PASSED SUCCESSFULLY!")
    print("=======================================================")
