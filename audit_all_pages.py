import asyncio
from playwright.async_api import async_playwright
import os

async def audit_all_pages():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={'width': 1280, 'height': 2000})

        pages = ["index.html", "watchlist.html", "analytics.html"]

        for page_name in pages:
            page = await context.new_page()
            filepath = f"file://{os.getcwd()}/{page_name}"
            await page.goto(filepath)
            await page.wait_for_timeout(2000)

            screenshot_path = f"verification/screenshots/{page_name.replace('.html', '')}_audit.png"
            await page.screenshot(path=screenshot_path, full_page=True)
            print(f"Audited {page_name} -> {screenshot_path}")

            # Check for JS errors or critical elements
            if page_name == "watchlist.html":
                count = await page.locator(".asset-card").count()
                print(f"Watchlist Assets: {count}")
                if count < 5: print("WARNING: Watchlist assets low.")

            if page_name == "analytics.html":
                rsi = await page.inner_text("#rsi-val")
                print(f"Analytics RSI Value: {rsi}")

            await page.close()

        await browser.close()

if __name__ == "__main__":
    asyncio.run(audit_all_pages())
