import asyncio
from playwright.async_api import async_playwright
import os

async def verify_homepage():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={'width': 1280, 'height': 3000})
        page = await context.new_page()

        # Load the local index.html
        filepath = f"file://{os.getcwd()}/index.html"
        await page.goto(filepath)

        # Wait for animations and charts to initialize
        await page.wait_for_timeout(2000)

        # Capture screenshot
        screenshot_path = "verification/screenshots/homepage_audit.png"
        await page.screenshot(path=screenshot_path, full_page=True)
        print(f"Screenshot saved to {screenshot_path}")

        # Basic functional checks
        title = await page.title()
        print(f"Page Title: {title}")

        nifty_price = await page.inner_text("#hero-nifty-price")
        print(f"Initial Nifty Price: {nifty_price}")

        # Wait for price update
        await page.wait_for_timeout(2000)
        new_nifty_price = await page.inner_text("#hero-nifty-price")
        print(f"Updated Nifty Price: {new_nifty_price}")

        if nifty_price != new_nifty_price:
            print("SUCCESS: Real-time price simulation is active.")
        else:
            print("FAILURE: Price did not update.")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_homepage())
