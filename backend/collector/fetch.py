from playwright.async_api import async_playwright

async def render_page(url: str):
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            await page.goto(url, wait_until="networkidle", timeout=20000)
            text = await page.inner_text("body")
            screenshot_path = "/tmp/spotfake_page.png"
            await page.screenshot(path=screenshot_path, full_page=True)
            html = await page.content()
            await browser.close()
        return {"visible_text": text, "screenshot_path": screenshot_path, "html": html}
    except Exception as e:
        return {"visible_text": "", "screenshot_path": "", "html": f"ERROR: {e}"}
