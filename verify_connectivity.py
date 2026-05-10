import asyncio
from playwright.async_api import async_playwright

async def verify_connectivity():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Test Homepage -> Watchlist
        await page.goto('file:///app/index.html')
        await page.click('text=Watchlist')
        await asyncio.sleep(1)
        assert 'watchlist.html' in page.url
        print("Homepage -> Watchlist: OK")

        # Test Watchlist -> Analytics
        await page.click('text=Analytics')
        await asyncio.sleep(1)
        assert 'analytics.html' in page.url
        print("Watchlist -> Analytics: OK")

        # Test Analytics -> Homepage (Market link)
        await page.click('text=Market')
        await asyncio.sleep(1)
        assert 'index.html' in page.url
        print("Analytics -> Homepage: OK")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_connectivity())
