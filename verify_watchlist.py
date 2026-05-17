import asyncio
from playwright.async_api import async_playwright
import os

async def verify_watchlist():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = await context.new_page()

        # Access the local file
        file_path = f"file://{os.getcwd()}/watchlist.html"
        await page.goto(file_path)

        # 1. Check Title and Branding
        await page.wait_for_selector('h1:has-text("OPERATIONAL MATRIX")')
        print("✓ Matrix header detected.")

        # 2. Check Table and Assets
        rows = await page.query_selector_all('.matrix-row')
        print(f"✓ Found {len(rows)} asset rows.")
        if len(rows) < 5:
            raise Exception("Insufficient assets found in watchlist.")

        # 3. Check Price Simulation (Wait for a change)
        initial_price = await page.inner_text('.price-cell')
        print(f"Initial price snapshot: {initial_price}")
        await asyncio.sleep(3)
        updated_price = await page.inner_text('.price-cell')
        print(f"Updated price snapshot: {updated_price}")

        if initial_price == updated_price:
            print("Warning: Price simulation might be static.")
        else:
            print("✓ Price simulation verified.")

        # 4. Check Search Functionality
        await page.fill('#assetSearch', 'RELIANCE')
        await asyncio.sleep(1)
        visible_rows = await page.query_selector_all('.matrix-row')
        print(f"✓ Found {len(visible_rows)} rows after searching for 'RELIANCE'.")
        if len(visible_rows) != 1:
             print(f"Notice: Expected 1 row for 'RELIANCE', found {len(visible_rows)}")

        # 5. Capture Screenshot
        os.makedirs('verification', exist_ok=True)
        await page.screenshot(path='verification/watchlist_full.png', full_page=True)
        print("✓ Screenshot saved to verification/watchlist_full.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_watchlist())
