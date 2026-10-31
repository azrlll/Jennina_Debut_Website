with open('test_invitation.py', 'r', encoding='utf-8') as f:
    code = f.read()

target = """    # Check dividers
    dividers_count = page.locator(".royal-floral-divider").count()
    assert dividers_count >= 10, f"Expected at least 10 gold floral dividers, got {dividers_count}"
    print(f"  [PASS] {dividers_count} Gold Floral Dividers verified across entire page")"""

music_test = """    # Check dividers
    dividers_count = page.locator(".royal-floral-divider").count()
    assert dividers_count >= 10, f"Expected at least 10 gold floral dividers, got {dividers_count}"
    print(f"  [PASS] {dividers_count} Gold Floral Dividers verified across entire page")

    # =========================================================================
    # PHASE 6: ROYAL BACKGROUND MUSIC CONTROLLER VERIFICATION (DESKTOP)
    # =========================================================================
    print("\\n--- Testing Phase 6: Royal Background Music Controller ---")
    audio = page.locator("#bgMusic")
    assert audio.count() == 1, "Background audio element #bgMusic missing"
    src = page.evaluate("document.getElementById('bgMusic').getAttribute('src')")
    assert src == "assets/audio/young-and-beautiful.mp3", f"Expected src 'assets/audio/young-and-beautiful.mp3', got '{src}'"
    loop = page.evaluate("document.getElementById('bgMusic').loop")
    assert loop == True, "Audio loop must be true"
    vol = page.evaluate("document.getElementById('bgMusic').volume")
    assert round(vol, 2) == 0.30, f"Expected default volume 0.30 (30%), got {vol}"
    print(f"  [PASS] Audio element configured: src='{src}', loop={loop}, volume={vol}")

    music_btn = page.locator("#musicToggleBtn")
    assert music_btn.is_visible(), "Music toggle button #musicToggleBtn is not visible"
    assert "royal-music-btn" in music_btn.get_attribute("class"), "Button missing royal-music-btn class"
    btn_box = music_btn.bounding_box()
    assert btn_box['x'] > 1280 * 0.8, "Music button should be fixed in bottom-right"
    assert btn_box['y'] > 850 * 0.8, "Music button should be fixed in bottom-right"
    # Clicking toggle button without file handles gracefully
    music_btn.click()
    page.wait_for_timeout(200)
    print("  [PASS] Floating music button verified in bottom-right with graceful interaction")"""

c_code = code.replace('\r\n', '\n')
if target in c_code:
    c_code = c_code.replace(target, music_test, 1)
    with open('test_invitation.py', 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(c_code)
    print("test_invitation.py updated successfully with music verification tests.")
else:
    print("Warning: target not found in test_invitation.py")
