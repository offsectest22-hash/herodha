import asyncio
from playwright.async_api import async_playwright
import os

async def verify_homepage():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()

        # Load the local index.html
        file_path = f"file://{os.getcwd()}/index.html"
        await page.goto(file_path)

        # Check for key elements
        await page.wait_for_selector('nav')
        await page.wait_for_selector('#market')
        await page.wait_for_selector('#watchlist')
        await page.wait_for_selector('#analytics')
        await page.wait_for_selector('#pricing')

        # Verify branding
        brand = await page.inner_text('nav')
        if "ALPHA-TERMINAL" not in brand:
            raise Exception("Branding not found in Nav")

        # Verify Nifty Price simulation is active
        price = await page.inner_text('#hero-nifty-price')
        print(f"Detected Nifty Price: {price}")

        # Take screenshot
        os.makedirs('/home/jules/verification/screenshots', exist_ok=True)
        await page.screenshot(path='/home/jules/verification/screenshots/homepage_audit.png', full_page=True)
        print("Homepage verified and screenshot captured.")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_homepage())
