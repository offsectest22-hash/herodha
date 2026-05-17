import asyncio
from playwright.async_api import async_playwright
import os

async def verify_connectivity():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = await context.new_page()

        base_url = f"file://{os.getcwd()}"

        print("--- Testing Homepage Connectivity ---")
        await page.goto(f"{base_url}/index.html")

        # Homepage -> Watchlist
        await page.click('nav a[href="watchlist.html"]')
        await page.wait_for_selector('h1:has-text("OPERATIONAL MATRIX")')
        print("✓ Homepage to Watchlist: OK")

        # Watchlist -> Analytics
        await page.click('nav a[href="analytics.html"]')
        await page.wait_for_selector('h2:has-text("NIFTY 50")')
        print("✓ Watchlist to Analytics: OK")

        # Analytics -> Homepage
        await page.click('nav a[href="index.html"]')
        await page.wait_for_selector('h1:has-text("PRECISION")')
        print("✓ Analytics to Homepage: OK")

        # Test CTAs
        print("--- Testing CTA Connectivity ---")
        # Launch Terminal button on Hero
        await page.click('a:has-text("LAUNCH TERMINAL")')
        await page.wait_for_selector('h2:has-text("NIFTY 50")')
        print("✓ Hero CTA to Analytics: OK")

        await page.goto(f"{base_url}/index.html")
        # Manage Assets link on Watchlist section
        await page.click('a:has-text("MANAGE ASSETS")')
        await page.wait_for_selector('h1:has-text("OPERATIONAL MATRIX")')
        print("✓ Watchlist Section CTA to Watchlist Page: OK")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_connectivity())
