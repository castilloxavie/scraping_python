import asyncio
from playwright.async_api import async_playwright

async def main():
    url = "https://quotes.toscrape.com/scroll"
    
    SCROLL_PAUSE_TIME = 3
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto(url)
        
        quote_set = set()
        last_height = await page.evaluate("document.body.scrollHeight")
        
        for x in range(3):
            await page.evaluate("window.scrollTo(0, document.body.scrollHeight);")
            await page.wait_for_timeout(SCROLL_PAUSE_TIME * 1000)
            
            quote_element = await page.query_selector_all(".quote")
            for quote in quote_element:
                text_span = await quote.query_selector(".text")
                if text_span:
                    text = await text_span.inner_text()
                    quote_set.add(text)
            
            new_height = await page.evaluate("document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height
        await browser.close()
    print(f"Total de las frases cargadas: {len(quote_set)}")
    for quote in quote_set:
        print(quote)

asyncio.run(main())        
    
