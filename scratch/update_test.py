with open('test_invitation.py', 'r', encoding='utf-8') as f:
    code = f.read()

target = """    page.screenshot(path="reference/desktop_09_attire_section.png")

    # =========================================================================
    # PHASE 4 - SECTION 2: GIFT GUIDE (DESKTOP)"""

replacement = """    # Interactive Attire Color Selection Tests
    print("  Testing Interactive Attire Color Selection...")
    # Test Roses Navy Blue selection (1-to-1 match)
    roses_swatches.nth(0).click()
    page.wait_for_timeout(250)
    assert "swatch-selected" in roses_swatches.nth(0).get_attribute("class"), "Navy Blue swatch not selected"
    assert "card-highlighted" in men_outfits.nth(0).get_attribute("class"), "Men outfit 0 not highlighted for Navy Blue"
    assert "card-dimmed" in men_outfits.nth(1).get_attribute("class"), "Men outfit 1 not dimmed"

    # Test Roses Black selection (1-to-many matches: [2, 4])
    roses_swatches.nth(1).click()
    page.wait_for_timeout(250)
    assert "swatch-selected" not in roses_swatches.nth(0).get_attribute("class"), "Navy Blue did not deselect"
    assert "card-highlighted" in men_outfits.nth(2).get_attribute("class"), "Men outfit 2 not highlighted for Black"
    assert "card-highlighted" in men_outfits.nth(4).get_attribute("class"), "Men outfit 4 not highlighted for Black"

    # Test Toggle-off on Black
    roses_swatches.nth(1).click()
    page.wait_for_timeout(250)
    assert "swatch-selected" not in roses_swatches.nth(1).get_attribute("class"), "Black swatch did not toggle off"
    assert "has-active-filter" not in page.locator("#galleryRoses").get_attribute("class"), "galleryRoses still has active filter"

    # Test Guests Ivory selection (matches: [1, 4]) and Independence from Roses
    guests_swatches.nth(0).click()
    page.wait_for_timeout(250)
    assert "swatch-selected" in guests_swatches.nth(0).get_attribute("class"), "Ivory swatch not selected in Guests"
    assert "card-highlighted" in women_outfits.nth(1).get_attribute("class"), "Women outfit 1 not highlighted for Ivory"
    assert "card-highlighted" in women_outfits.nth(4).get_attribute("class"), "Women outfit 4 not highlighted for Ivory"
    assert "has-active-filter" not in page.locator("#galleryRoses").get_attribute("class"), "Roses filter affected by Guests!"

    # Toggle off Guests
    guests_swatches.nth(0).click()
    page.wait_for_timeout(250)
    print("  [PASS] Interactive color selection and outfit highlighting fully verified")

    page.screenshot(path="reference/desktop_09_attire_section.png")

    # =========================================================================
    # PHASE 4 - SECTION 2: GIFT GUIDE (DESKTOP)"""

c_code = code.replace('\r\n', '\n')
if target in c_code:
    c_code = c_code.replace(target, replacement, 1)
    with open('test_invitation.py', 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(c_code)
    print("test_invitation.py successfully updated with attire interaction tests!")
else:
    print("Warning: target not found in test_invitation.py")
