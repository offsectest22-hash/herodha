import asyncio
from playwright.async_api import async_playwright
import os

async def verify_analytics():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()

        # Load the local analytics.html
        file_path = f"file://{os.getcwd()}/analytics.html"
        await page.goto(file_path)

        # Check for key terminal elements
        await page.wait_for_selector('#terminalChart')
        await page.wait_for_selector('#btn-nifty')
        await page.wait_for_selector('#btn-sensex')
        await page.wait_for_selector('#btn-reliance')
        await page.wait_for_selector('#rsi-val')
        await page.wait_for_selector('#live-tape')

        # Verify Chart title
        title = await page.inner_text('#chart-title')
        print(f"Active Asset: {title}")

        # Test Asset Switching
        await page.click('#btn-sensex')
        await asyncio.sleep(1) # wait for simulation update
        new_title = await page.inner_text('#chart-title')
        print(f"Asset after switch: {new_title}")
        if new_title != "SENSEX":
            raise Exception("Asset switching failed")

        # Test Order Execution Toast
        await page.click('button:has-text("PLACE BUY ORDER")')
        await page.wait_for_selector('#toast.show')
        print("Order execution toast verified.")

        # Take screenshot
        os.makedirs('/home/jules/verification/screenshots', exist_ok=True)
        await page.screenshot(path='/home/jules/verification/screenshots/analytics_audit.png', full_page=True)
        print("Analytics page verified and screenshot captured.")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_analytics())
