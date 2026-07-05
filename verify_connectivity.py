import asyncio
from playwright.async_api import async_playwright
import os

async def verify_connectivity():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        base_url = f"file://{os.getcwd()}"

        # 1. Start at Homepage
        print("🔗 Testing Homepage...")
        await page.goto(f"{base_url}/index.html")
        await page.wait_for_selector('nav')

        # 2. Go to Watchlist
        print("🔗 Navigating to Watchlist...")
        await page.click('nav a[href="watchlist.html"]')
        await page.wait_for_selector('#watchlist-body')
        print(f"✅ Reached Watchlist: {page.url}")

        # 3. Go to Analytics from Watchlist
        print("🔗 Navigating to Analytics...")
        await page.click('nav a[href="analytics.html"]')
        await page.wait_for_selector('#terminalChart')
        print(f"✅ Reached Analytics: {page.url}")

        # 4. Go back to Homepage
        print("🔗 Navigating back to Homepage...")
        await page.click('nav a[href="index.html"]')
        await page.wait_for_selector('#market')
        print(f"✅ Reached Homepage: {page.url}")

        # Final visual audit
        screenshot_dir = "/home/jules/verification/screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        await page.screenshot(path=f"{screenshot_dir}/connectivity_audit.png")
        print(f"📸 Final audit screenshot saved.")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_connectivity())
