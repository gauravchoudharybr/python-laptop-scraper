import asyncio
import json
from playwright.async_api import async_playwright

MAIN_URL = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"


#TODO:: For product details page
async def get_description(browser, url, retries=3):
    for attempt in range(1, retries + 1):
        detail_page = await browser.new_page()
        try:
            await detail_page.goto(url, timeout=60000, wait_until="domcontentloaded")
            description = await detail_page.locator(".description").inner_text()
            await detail_page.close()
            return description
        except Exception as e:
            print(f"[Attempt {attempt}] Failed to load {url}: {e}")
            await detail_page.close()
            if attempt == retries:
                return "Description not available"
            await asyncio.sleep(2)  #Delay for Retry

async def scrape():
    data = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(MAIN_URL)

        while True:
            products = await page.locator(".thumbnail").all()
            for product in products:
                title = await product.locator("h4 a").inner_text()
                price = await product.locator(".pull-right.price").inner_text()
                rating = int(await product.locator("p[data-rating]").get_attribute("data-rating"))
                reviews_count = int(await product.locator(".review-count span[itemprop='reviewCount']").inner_text())
                product_url = "https://webscraper.io" + await product.locator("h4 a").get_attribute("href")

                #Todo :: Description of the product
                description = await get_description(browser, product_url, retries=3)

                data.append({
                    "title": title,
                    "price": price,
                    "rating": rating,
                    "reviews_count": reviews_count,
                    "product_url": product_url,
                    "description": description
                })

            # Pagination
            next_button = page.locator("li.next a")
            if await next_button.count() == 0 or not await next_button.is_enabled():
                break
            await next_button.click()
            await page.wait_for_load_state("networkidle")

        await browser.close()

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        print('Json file created')

if __name__ == "__main__":
    asyncio.run(scrape())
