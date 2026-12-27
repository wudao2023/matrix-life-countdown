import json
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

SRC = Path(r"C:\Users\29062\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\生命倒计时 · Matrix.html")
OUT = Path(r"C:\Users\29062\WorkBuddy\2026-12-07-09-10-36\matrix_gif_frames")
FRAMES = 60

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
    page.goto(SRC.as_uri(), wait_until="load")
    page.evaluate("""() => {
        document.querySelector('.tip')?.remove();
        document.querySelectorAll('div').forEach(e => {
            if (e.textContent.trim() === '\\u25b6 \\u70b9\\u51fb\\u8fdb\\u5165\\u5168\\u5c4f') e.remove();
        });
    }""")
    page.wait_for_timeout(4000)
    stamps = []
    for i in range(FRAMES):
        stamps.append(time.time())
        page.screenshot(path=str(OUT / f"frame_{i:03d}.png"))
        page.wait_for_timeout(90)
    browser.close()

durations = []
for i in range(FRAMES):
    if i + 1 < FRAMES:
        ms = round((stamps[i + 1] - stamps[i]) * 1000)
    else:
        ms = round((stamps[-1] - stamps[-2]) * 1000)
    durations.append(max(60, min(200, ms)))

(OUT / "durations.json").write_text(json.dumps(durations), encoding="utf-8")
print("captured", FRAMES, "frames; avg duration", round(sum(durations) / len(durations)), "ms")
