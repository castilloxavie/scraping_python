import asyncio
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright


async def main():
    url = "https://quotes.toscrape.com/scroll"
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        
        await page.goto(url)
        await page.wait_for_timeout(3000)
        
        html = await page.content()
        await browser.close()
        
        soup = BeautifulSoup(html, "html.parser")
        quotes = soup.select("div.quote")
        
        print(f"Citas encontradas: {len(quotes)}")
        
        for quote in quotes:
            text = quote.find("span", class_="text").get_text()
            author = quote.find("small", class_="author").get_text()
            print(f"{text} - {author}")

asyncio.run(main())
