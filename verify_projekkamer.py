import os
from playwright.sync_api import sync_playwright

def run_cuj(page):
    # Navigate to local file or start server
    # Since we can serve the folder using python http server, let's use the local server setup
    page.goto("http://localhost:8000/projekkamer/index.html")
    page.wait_for_timeout(1000)

    # 1. Take home screenshot
    page.screenshot(path="/home/jules/verification/screenshots/dashboard_af.png")
    page.wait_for_timeout(500)

    # 2. Toggle Language to English
    page.click("#lang-en")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/dashboard_en.png")

    # 3. Switch to AI Agents Tab
    page.click("a[href='#agents']")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/agents_tab.png")

    # 4. Run simulated task
    page.click("button:has-text('Run Agent Task')")
    page.wait_for_timeout(1500)
    page.screenshot(path="/home/jules/verification/screenshots/agent_run.png")

    # 5. Switch to Database Schema Tab
    page.click("a[href='#database']")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/database_tab.png")

    # 6. Switch to Prompts Tab
    page.click("a[href='#prompts']")
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/prompts_tab.png")

if __name__ == "__main__":
    os.makedirs("/home/jules/verification/videos", exist_ok=True)
    os.makedirs("/home/jules/verification/screenshots", exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="/home/jules/verification/videos"
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
