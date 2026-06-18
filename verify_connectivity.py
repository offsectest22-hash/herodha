import asyncio
from playwright.async_api import async_playwright
import os

async def verify_connectivity():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        files = ['index.html', 'analytics.html', 'watchlist.html']
        base_url = f"file://{os.getcwd()}/"

        for file in files:
            print(f"Checking links on {file}...")
            await page.goto(base_url + file)

            # Get all internal links
            links = await page.eval_on_selector_all('a', "elements => elements.map(e => e.getAttribute('href'))")

            for link in links:
                if not link or link == '#' or link.startswith('http'):
                    continue

                # Normalize link
                target = link.split('#')[0]
                if not target:
                    continue

                target_path = os.path.join(os.getcwd(), target)
                if not os.path.exists(target_path):
                    print(f"  [ERROR] Broken link on {file}: {link} (Target {target_path} not found)")
                else:
                    print(f"  [OK] {link}")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify_connectivity())
