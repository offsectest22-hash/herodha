import asyncio
from playwright.async_api import async_playwright
import os

async def verify_homepage():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        # Load local index.html
        path = f"file://{os.getcwd()}/index.html"
        await page.goto(path)

        # Check Title
        title = await page.title()
        print(f"Title: {title}")
        assert "Alpha-Terminal" in title

        # Check Hero Sections
        hero_text = await page.inner_text("h1")
        print(f"Hero Text: {hero_text}")
        assert "PRECISION" in hero_text

        # Check for Canvas (Charts)
        charts_count = await page.locator("canvas").count()
        print(f"Canvas Charts found: {charts_count}")
        assert charts_count >= 1

        # Check Navigation links
        nav_links = page.locator("nav a")
        count = await nav_links.count()
        print(f"Nav links found: {count}")

        # Capture Screenshot
        os.makedirs("verification", exist_ok=True)
        await page.screenshot(path="verification/homepage.png", full_page=True)
        print("Screenshot saved: verification/homepage.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_homepage())
