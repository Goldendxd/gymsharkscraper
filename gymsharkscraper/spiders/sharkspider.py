import scrapy


class SharkspiderSpider(scrapy.Spider):
    name = "sharkspider"
    allowed_domains = ["row.gymshark.com"]
    start_urls = ["https://row.gymshark.com/collections/new-releases/mens"]

    def parse(self, response):
        pass
