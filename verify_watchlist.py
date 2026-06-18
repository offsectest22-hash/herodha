import asyncio
from playwright.async_api import async_playwright
import os

async def verify_watchlist():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()

        # Load the local watchlist.html
        file_path = f"file://{os.getcwd()}/watchlist.html"
        await page.goto(file_path)

        # Check for key elements
        await page.wait_for_selector('h1:has-text("OPERATIONAL MATRIX")')
        await page.wait_for_selector('#watchlist-body')
        await page.wait_for_selector('#asset-search')
        await page.wait_for_selector('#news-feed')

        # Verify assets are rendered
        rows = await page.query_selector_all('#watchlist-body tr')
        print(f"Number of assets in watchlist: {len(rows)}")
        if len(rows) == 0:
            raise Exception("No assets rendered in watchlist")

        # Test Search
        await page.fill('#asset-search', 'RELIANCE')
        await asyncio.sleep(0.5)
        filtered_rows = await page.query_selector_all('#watchlist-body tr')
        print(f"Assets after searching 'RELIANCE': {len(filtered_rows)}")
        if len(filtered_rows) == 0:
             raise Exception("Search failed to find RELIANCE")

        # Check sparklines (canvas)
        sparklines = await page.query_selector_all('canvas')
        print(f"Number of sparklines: {len(sparklines)}")

        # Take screenshot
        os.makedirs('/home/jules/verification/screenshots', exist_ok=True)
        await page.screenshot(path='/home/jules/verification/screenshots/watchlist_audit.png', full_page=True)
        print("Watchlist page verified and screenshot captured.")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_watchlist())
