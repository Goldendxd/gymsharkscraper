import json
import re
import scrapy
from gymsharkscraper.items import ProductItem


class SharkSpider(scrapy.Spider):
    name = "sharkspider"
    PAGE_URL = "https://row.gymshark.com/collections/new-releases/mens"
    API_URL = "https://row.gymshark.com/api/products/by-handles"
    LOCALE = "en-RW"
    BATCH = 20

    API_HEADERS = {
        "Content-Type": "application/json",
        "Origin": "https://row.gymshark.com",
        "Referer": "https://row.gymshark.com/collections/new-releases/mens",
    }

    async def start(self):
        yield scrapy.Request(self.PAGE_URL, callback=self.parse_page)

    def parse_page(self, response):
        # Same card logic as the old spider that returned the right products
        urls = []
        for card in response.css("div[class*='product-card']"):
            href = card.css("a::attr(href)").get()
            if not href or "/products/" not in href:
                continue
            url = response.urljoin(href)
            if url not in urls:
                urls.append(url)

        handles = [u.split("?")[0].rstrip("/").split("/")[-1] for u in urls]
        self.logger.info(f"STATUS {response.status} | links found: {len(urls)}")
        self.logger.info(f"FIRST LINKS: {urls[:5]}")

        for i in range(0, len(handles), self.BATCH):
            body = {"handles": handles[i:i + self.BATCH], "locale": self.LOCALE}
            yield scrapy.Request(
                self.API_URL,
                method="POST",
                headers=self.API_HEADERS,
                body=json.dumps(body),
                callback=self.parse_api,
            )

    def parse_api(self, response):
        self.logger.info(f"API STATUS {response.status}")
        for p in response.json().get("products", []):
            desc = re.sub(r"<[^>]+>", " ", p.get("description") or "")
            desc = desc.replace("&amp;", "&")
            desc = re.sub(r"\s+", " ", desc).strip()

            item = ProductItem()
            item["name"] = p.get("title")
            item["color"] = p.get("colour")
            item["type"] = p.get("type")
            item["price"] = p.get("price")
            item["discount"] = p.get("discountPercentage")
            item["gender"] = ", ".join(p.get("gender") or [])
            item["description"] = desc
            item["url"] = f"https://row.gymshark.com/products/{p.get('handle')}"
            yield item