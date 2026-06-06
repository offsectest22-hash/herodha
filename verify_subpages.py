import asyncio
from playwright.async_api import async_playwright
import os

async def verify_subpages():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        base_path = f"file://{os.getcwd()}/"

        # Verify Analytics
        await page.goto(base_path + "analytics.html")
        rsi = await page.inner_text("#rsi-val")
        print(f"Analytics RSI: {rsi}")
        assert rsi != ""
        await page.screenshot(path="verification/analytics.png", full_page=True)

        # Verify Watchlist
        await page.goto(base_path + "watchlist.html")
        rows = await page.locator(".asset-row").count()
        print(f"Watchlist Rows: {rows}")
        assert rows >= 3
        await page.screenshot(path="verification/watchlist.png", full_page=True)

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_subpages())
