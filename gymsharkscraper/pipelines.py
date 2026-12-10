import re
from scrapy.exceptions import DropItem

CATEGORY_MAP = {
    "LS Tops": "Long Sleeve Tops",
    "SS Tops": "Short Sleeve Tops",
}

PRODUCT_TYPE_MAP = {
    "t_shirt": "T-Shirt",
    "hoodie": "Hoodie",
    "crew": "Crewneck Sweatshirt",
    "joggers": "Joggers",
    "trainer": "Trainer Socks",
}


def pretty(text):
    return text.replace("_", " ").strip().title()


class CleanPipeline:
    def process_item(self, item, spider):
        name = re.sub(r"\s+", " ", item.get("name") or "").strip()
        if not name:
            raise DropItem("empty name")
        item["name"] = name

        parts = [p.strip() for p in (item.get("type") or "").split(">")]
        parts += [""] * (4 - len(parts))
        department, section, category, product_type = parts[:4]

        item["department"] = department
        item["section"] = section
        item["category"] = CATEGORY_MAP.get(category, category)
        item["product_type"] = PRODUCT_TYPE_MAP.get(product_type, pretty(product_type))

        match = re.search(r"SKU:\s*(\S+)", item.get("description") or "")
        item["sku"] = match.group(1) if match else None

        return item


class DedupePipeline:
    def __init__(self):
        self.seen = set()

    def process_item(self, item, spider):
        if item["url"] in self.seen:
            raise DropItem(f"duplicate {item['url']}")
        self.seen.add(item["url"])
        return item