import asyncio
from playwright.async_api import async_playwright
import os

async def verify_analytics():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        path = os.path.abspath("analytics.html")
        await page.goto(f"file://{path}")

        print("Verifying Analytics Page...")

        # Check RSI visibility
        rsi = await page.inner_text("#rsi-val")
        print(f"RSI Value detected: {rsi}")
        assert len(rsi) > 0

        # Check Sidebar
        sidebar_items = await page.query_selector_all(".sidebar-item")
        print(f"Found {len(sidebar_items)} assets in sidebar.")
        assert len(sidebar_items) >= 4

        # Check Header
        header_nifty = await page.inner_text("#header-nifty")
        print(f"Header Nifty: {header_nifty}")
        assert "22," in header_nifty or "21," in header_nifty or "23," in header_nifty

        # Capture Screenshot
        os.makedirs("verification", exist_ok=True)
        await page.screenshot(path="verification/analytics_full.png", full_page=True)
        print("Screenshot captured: verification/analytics_full.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_analytics())
