# Gymshark Scraper

A Python web-scraping project built with [Scrapy](https://scrapy.org/). The
repository currently contains the Scrapy project scaffold; add spiders under
`gymsharkscraper/spiders/` to define what the scraper collects.

## Requirements

- Python 3.9 or newer

## Setup

From the directory containing `scrapy.cfg`, create and activate a virtual
environment, then install the project dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Use

Create a spider for a site you are permitted to crawl:

```powershell
scrapy genspider products example.com
```

List available spiders and run one:

```powershell
scrapy list
scrapy crawl products
```

Scrapy respects `robots.txt` by default, and this project's settings limit
requests to one per domain with a one-second download delay. Follow the target
site's terms and applicable laws when crawling.
