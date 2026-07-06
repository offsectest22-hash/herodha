import asyncio
from playwright.async_api import async_playwright
import os

async def verify_connectivity():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={'width': 1280, 'height': 800})
        page = await context.new_page()

        base_url = f"file://{os.getcwd()}/"

        # 1. Start at Homepage
        await page.goto(base_url + "index.html")
        print("Visited Homepage")

        # 2. Navigate to Watchlist
        # Note: Homepage nav now points to watchlist.html
        await page.click("nav a:has-text('WATCHLIST')")
        await page.wait_for_timeout(1000)
        print(f"Current URL after 'WATCHLIST' click: {page.url}")
        if "watchlist.html" in page.url:
            print("SUCCESS: Homepage -> Watchlist navigation working.")
        else:
            print("FAILURE: Homepage -> Watchlist navigation failed.")

        # 3. Navigate back to Home from Watchlist
        await page.click("nav a:has-text('ALPHA-TERMINAL')")
        await page.wait_for_timeout(1000)
        print(f"Current URL after logo click in Watchlist: {page.url}")

        # 4. Navigate to Analytics from Home
        await page.click("text=LAUNCH TERMINAL")
        await page.wait_for_timeout(1000)
        print(f"Current URL after 'LAUNCH TERMINAL': {page.url}")
        if "analytics.html" in page.url:
            print("SUCCESS: Homepage -> Analytics navigation working.")
        else:
            print("FAILURE: Homepage -> Analytics navigation failed.")

        # 5. Navigate from Analytics to Watchlist
        await page.click("nav a:has-text('WATCHLIST')")
        await page.wait_for_timeout(1000)
        print(f"Current URL after 'WATCHLIST' click in Analytics: {page.url}")
        if "watchlist.html" in page.url:
            print("SUCCESS: Analytics -> Watchlist navigation working.")
        else:
            print("FAILURE: Analytics -> Watchlist navigation failed.")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_connectivity())
