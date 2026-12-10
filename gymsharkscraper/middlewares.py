import os
import random


class RandomUserAgentMiddleware:
    def __init__(self, agents):
        self.agents = agents

    @classmethod
    def from_crawler(cls, crawler):
        name = crawler.settings.get("USER_AGENT_FILE", "headers.txt")
        path = os.path.join(os.path.dirname(__file__), name)
        with open(path, encoding="utf-8") as f:
            agents = [line.strip() for line in f if line.strip()]
        return cls(agents)

    def process_request(self, request, spider):
        request.headers["User-Agent"] = random.choice(self.agents)