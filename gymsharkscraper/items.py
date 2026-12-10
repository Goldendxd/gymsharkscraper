import scrapy


class ProductItem(scrapy.Item):
    name = scrapy.Field()
    color = scrapy.Field()
    type = scrapy.Field()
    department = scrapy.Field()
    section = scrapy.Field()
    category = scrapy.Field()
    product_type = scrapy.Field()
    price = scrapy.Field()
    discount = scrapy.Field()
    gender = scrapy.Field()
    sku = scrapy.Field()
    description = scrapy.Field()
    url = scrapy.Field()