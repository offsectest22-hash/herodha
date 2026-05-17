import asyncio
from playwright.async_api import async_playwright
import os

async def verify_homepage():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Access the local file
        path = os.path.abspath("index.html")
        await page.goto(f"file://{path}")

        print("Verifying Homepage...")

        # Check Title
        title = await page.title()
        print(f"Title: {title}")
        assert "Alpha-Terminal" in title

        # Check Hero Price
        price = await page.inner_text("#hero-nifty-price")
        print(f"Hero Nifty Price: {price}")
        assert len(price) > 0

        # Check Navigation Links
        nav_links = await page.query_selector_all("nav a")
        print(f"Found {len(nav_links)} navigation links.")
        assert len(nav_links) >= 4

        # Check Sections
        sections = ["market", "watchlist", "analytics", "pricing"]
        for section in sections:
            element = await page.query_selector(f"#{section}")
            assert element is not None
            print(f"Section #{section} exists.")

        # Capture Screenshot
        os.makedirs("verification", exist_ok=True)
        await page.screenshot(path="verification/homepage_full.png", full_page=True)
        print("Screenshot captured: verification/homepage_full.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_homepage())
