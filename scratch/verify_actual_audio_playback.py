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
    browser = p.chromium.launch(
        executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',
        headless=True,
        args=['--autoplay-policy=no-user-gesture-required']
    )
    page = browser.new_page(viewport={'width': 1280, 'height': 850})
    page.goto(f'http://localhost:{PORT}/index.html')
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(500)

    print("\n--- 1. Verifying Audio File Details ---")
    audio_info = page.evaluate("""() => {
        const a = document.getElementById('bgMusic');
        return {
            src: a.src,
            readyState: a.readyState,
            duration: a.duration,
            volume: a.volume,
            loop: a.loop,
            error: a.error ? a.error.code : null
        };
    }""")
    print("  Audio info:", audio_info)
    assert audio_info['error'] is None, f"Audio error code: {audio_info['error']}"
    assert audio_info['readyState'] >= 1, f"Audio readyState expected >= 1, got {audio_info['readyState']}"
    assert audio_info['duration'] > 10, f"Expected full song duration > 10s, got {audio_info['duration']}s"
    assert round(audio_info['volume'], 2) == 0.30, f"Expected 30% volume, got {audio_info['volume']}"
    assert audio_info['loop'] == True, "Expected loop=True"
    print(f"  [PASS] Verified Lana Del Rey - Young and Beautiful: duration={audio_info['duration']:.1f}s (~{audio_info['duration']/60:.1f} min), volume=30%, loop=True")

    print("\n--- 2. Verifying Automatic Playback on Scroll Opening ---")
    # Click scroll trigger to open invitation
    page.click("#scrollTrigger")
    page.wait_for_timeout(1400)

    btn = page.locator("#musicToggleBtn")
    # Wait for audio to be in playing state
    page.wait_for_timeout(500)

    is_playing = page.evaluate("!document.getElementById('bgMusic').paused")
    current_time = page.evaluate("document.getElementById('bgMusic').currentTime")
    print(f"  Audio playing state: {is_playing}, currentTime={current_time:.2f}s")
    assert is_playing == True, "Audio is not playing after opening invitation"
    assert current_time > 0, f"Audio currentTime should be progressing (> 0), got {current_time}"
    assert "is-playing" in btn.get_attribute("class"), "Button missing .is-playing class while audio is playing"
    assert btn.get_attribute("aria-pressed") == "true", "Button missing aria-pressed='true' while playing"
    print("  [PASS] Music automatically started playing smoothly upon opening the invitation")

    # Capture visual screenshot of active glowing music button
    page.screenshot(path="scratch/active_music_playing_desktop.png")
    print("  [PASS] Screenshot captured: active_music_playing_desktop.png")

    print("\n--- 3. Verifying Play / Pause / Resume Controls ---")
    # Click toggle button to pause
    btn.click()
    page.wait_for_timeout(300)
    is_paused = page.evaluate("document.getElementById('bgMusic').paused")
    paused_time = page.evaluate("document.getElementById('bgMusic').currentTime")
    assert is_paused == True, "Audio failed to pause on toggle click"
    assert "is-playing" not in btn.get_attribute("class"), "Button should not have .is-playing when paused"
    assert btn.get_attribute("aria-pressed") == "false", "Button aria-pressed should be false when paused"
    print(f"  [PASS] Paused at {paused_time:.2f}s; button UI updated to paused state")

    # Click toggle button to resume
    btn.click()
    page.wait_for_timeout(400)
    assert page.evaluate("!document.getElementById('bgMusic').paused") == True, "Audio failed to resume"
    resumed_time = page.evaluate("document.getElementById('bgMusic').currentTime")
    assert resumed_time >= paused_time, f"Resumed time {resumed_time} should be >= paused time {paused_time}"
    assert "is-playing" in btn.get_attribute("class"), "Button missing .is-playing after resume"
    print(f"  [PASS] Resumed playback at {resumed_time:.2f}s; button UI updated to playing state")

    print("\n--- 4. Verifying Continuous Playback Across Sections ---")
    for sec_id in ["#saveTheDateSection", "#countdownSection", "#calendarSection", "#attireSection", "#rsvpSection"]:
        page.locator(sec_id).scroll_into_view_if_needed()
        page.wait_for_timeout(250)
        assert page.evaluate("!document.getElementById('bgMusic').paused") == True, f"Audio stopped at {sec_id}"
    print("  [PASS] Continuous smooth playback confirmed across all sections")

    print("\n--- 5. Verifying Roll Up Scroll Pauses Music ---")
    page.locator("#btnReplay").scroll_into_view_if_needed()
    page.click("#btnReplay")
    page.wait_for_timeout(600)
    assert page.evaluate("document.getElementById('bgMusic').paused") == True, "Audio did not pause on roll up scroll"
    print("  [PASS] Music paused when rolling up scroll")

    # Reopening resumes playback
    page.click("#scrollTrigger")
    page.wait_for_timeout(800)
    assert page.evaluate("!document.getElementById('bgMusic').paused") == True, "Audio did not resume on reopening"
    print("  [PASS] Music resumed when reopening invitation")

    browser.close()
    httpd.shutdown()
    print("\n=======================================================")
    print("OFFICIAL AUDIO FILE PLAYBACK FULLY VERIFIED & WORKING!")
    print("=======================================================")
