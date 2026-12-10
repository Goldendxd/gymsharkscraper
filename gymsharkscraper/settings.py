BOT_NAME = "gymsharkscraper"
SPIDER_MODULES = ["gymsharkscraper.spiders"]
NEWSPIDER_MODULE = "gymsharkscraper.spiders"

ROBOTSTXT_OBEY = False

USER_AGENT_FILE = "headers.txt"

DEFAULT_REQUEST_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

DOWNLOADER_MIDDLEWARES = {
    "scrapy.downloadermiddlewares.useragent.UserAgentMiddleware": None,
    "gymsharkscraper.middlewares.RandomUserAgentMiddleware": 400,
}

ITEM_PIPELINES = {
    "gymsharkscraper.pipelines.CleanPipeline": 300,
    "gymsharkscraper.pipelines.DedupePipeline": 400,
}

CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1
AUTOTHROTTLE_ENABLED = True
RETRY_TIMES = 3

FEED_EXPORT_ENCODING = "utf-8"