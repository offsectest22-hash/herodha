import asyncio
from playwright.async_api import async_playwright
import os

async def verify_homepage():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={'width': 1280, 'height': 2000})
        page = await context.new_page()

        # Load the local index.html
        file_path = f"file://{os.getcwd()}/index.html"
        await page.goto(file_path)

        print("Verifying Hero Section...")
        await page.wait_for_selector("#hero-nifty-price")
        initial_price = await page.inner_text("#hero-nifty-price")
        print(f"Initial Nifty Price: {initial_price}")

        # Wait for price update (simulation runs every 1000ms)
        await page.wait_for_timeout(2000)
        updated_price = await page.inner_text("#hero-nifty-price")
        print(f"Updated Nifty Price: {updated_price}")

        if initial_price != updated_price:
            print("SUCCESS: Price simulation is active.")
        else:
            print("FAILURE: Price simulation not detected.")

        print("Checking key sections...")
        sections = ["#market", "#watchlist", "#analytics", "#pricing"]
        for section in sections:
            if await page.query_selector(section):
                print(f"SUCCESS: Section {section} found.")
            else:
                print(f"FAILURE: Section {section} missing.")

        # Check navigation
        nav_links = await page.query_selector_all("nav a")
        print(f"Found {len(nav_links)} navigation links.")

        # Take screenshot
        screenshot_path = "/home/jules/verification/screenshots/homepage_verify.png"
        await page.screenshot(path=screenshot_path, full_page=True)
        print(f"Screenshot saved to {screenshot_path}")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_homepage())
