import asyncio
from playwright.async_api import async_playwright
import os

async def verify_integrated_system():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        base_path = f"file://{os.getcwd()}/"

        # 1. Analytics Terminal - Order & Switching
        print("Testing Analytics Terminal features...")
        await page.goto(base_path + "analytics.html")

        # Test Asset Switching
        await page.click("button:has-text('TCS')")
        await asyncio.sleep(0.5)
        symbol_display = await page.inner_text("span.text-xs.font-black.tracking-widest")
        print(f"Asset Switch: Expected TCS / INR, Got: {symbol_display}")
        if "TCS" not in symbol_display:
            raise Exception("Asset switching failed")

        # Test Order Execution
        await page.click("#orderBtn")
        await page.wait_for_selector("#orderToast.show", timeout=5000)
        print("Success: Order executed and toast visible")

        # 2. Watchlist Matrix - Search & News
        print("\nTesting Watchlist Matrix features...")
        await page.goto(base_path + "watchlist.html")
        news_count = await page.locator(".news-card").count()
        print(f"News items detected: {news_count}")

        await page.keyboard.press("/")
        is_focused = await page.evaluate("document.activeElement.id === 'assetSearch'")
        print(f"Keyboard '/' focus success: {is_focused}")

        # 3. Final Connectivity Check (using actual link structure)
        print("\nTesting Global Navigation...")
        await page.goto(base_path + "index.html")

        # Check Section Link for Watchlist
        await page.click("a[href='watchlist.html']:has-text('Configure Matrix')")
        await page.wait_for_url("**/watchlist.html")
        print("Navigation: Homepage (Section) -> Watchlist [OK]")

        # Check Nav back to Home
        await page.click("nav a[href='index.html']")
        await page.wait_for_url("**/index.html")
        print("Navigation: Watchlist -> Homepage [OK]")

        # Check Live Terminal CTA
        await page.click("nav a:has-text('Live Terminal')")
        await page.wait_for_url("**/analytics.html")
        print("Navigation: Homepage (Nav CTA) -> Analytics [OK]")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_integrated_system())
