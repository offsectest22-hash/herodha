import asyncio
from playwright.async_api import async_playwright
import os

async def verify_pages():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        base_path = f"file://{os.getcwd()}/"

        print("Verifying watchlist connectivity...")
        await page.goto(base_path + "index.html")
        await page.click("a[href='watchlist.html']:has-text('Configure Matrix')")
        await page.wait_for_url("**/watchlist.html")
        print("Success: index.html -> watchlist.html")

        print("Verifying nav analytics connectivity...")
        await page.goto(base_path + "index.html")
        await page.click("nav a[href='analytics.html']:has-text('Live Terminal')")
        await page.wait_for_url("**/analytics.html")
        print("Success: index.html (nav) -> analytics.html")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_pages())
