import asyncio
from playwright.async_api import async_playwright
import os

async def verify_connectivity():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        base_path = f"file://{os.getcwd()}/"

        # 1. Homepage -> Analytics
        await page.goto(base_path + "index.html")
        await page.click("a[href='analytics.html']")
        await page.wait_for_timeout(1000)
        assert "analytics.html" in page.url
        print("Navigation: Homepage -> Analytics OK")

        # 2. Analytics -> Watchlist
        await page.click("a[href='watchlist.html']")
        await page.wait_for_timeout(1000)
        assert "watchlist.html" in page.url
        print("Navigation: Analytics -> Watchlist OK")

        # 3. Watchlist -> Homepage
        await page.click("a[href='index.html']")
        await page.wait_for_timeout(1000)
        assert "index.html" in page.url
        print("Navigation: Watchlist -> Homepage OK")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_connectivity())
