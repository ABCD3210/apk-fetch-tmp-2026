import asyncio
from playwright.async_api import async_playwright

URLS = [
    ("https://muse.ai", "01_home.png"),
    ("https://muse.ai/login", "02_login.png"),
]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width":1440,"height":900},
                                locale="en-US", timezone_id="America/New_York",
                                user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
        pg = await ctx.new_page()
        for url, name in URLS:
            try:
                r = await pg.goto(url, wait_until="networkidle", timeout=60000)
                print(url, "status", r.status if r else None)
                await pg.wait_for_timeout(4000)
                await pg.screenshot(path=name, full_page=False)
                print("saved", name, "final url", pg.url)
            except Exception as e:
                print("fail", url, e)
        await b.close()

asyncio.run(main())
