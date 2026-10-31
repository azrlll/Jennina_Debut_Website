from playwright.sync_api import sync_playwright
import os

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',
        headless=True,
        args=['--autoplay-policy=no-user-gesture-required']
    )
    page = browser.new_page()
    page.goto('file:///' + os.path.abspath('index.html').replace('\\', '/'))
    
    # Check audio element
    res = page.evaluate("""() => {
        const a = document.getElementById('bgMusic');
        return {
            src: a.src,
            readyState: a.readyState,
            error: a.error ? { code: a.error.code, message: a.error.message } : null,
            paused: a.paused
        };
    }""")
    print('Audio info:', res)
    browser.close()
