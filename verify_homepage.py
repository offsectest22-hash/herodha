import asyncio
from playwright.async_api import async_playwright
import os

async def verify_homepage():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={'width': 1280, 'height': 2000})
        page = await context.new_page()

        # Load the local index.html
        filepath = f"file://{os.getcwd()}/index.html"
        await page.goto(filepath)

        # Check for core sections based on updated implementation
        sections = {
            'Hero': '#market',
            'Ticker': '.ticker-container',
            'Watchlist': '#watchlist',
            'Analytics': '#analytics',
            'Pricing': '#pricing',
            'Nav': 'nav',
            'Footer': 'footer'
        }

        results = []
        for name, selector in sections.items():
            element = await page.query_selector(selector)
            status = "✅" if element else "❌"
            results.append(f"{status} {name} ({selector})")

        print("\n".join(results))

        # Check for specific interactive elements
        launch_btn = await page.query_selector('a:has-text("Launch Terminal")')
        print(f"{'✅' if launch_btn else '❌'} Launch Terminal CTA found")

        # Capture screenshot for manual review
        screenshot_dir = "/home/jules/verification/screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        await page.screenshot(path=f"{screenshot_dir}/homepage_final.png", full_page=True)
        print(f"\n📸 Full-page screenshot saved to {screenshot_dir}/homepage_final.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_homepage())
