import random

class ProxyManager:
    def __init__(self):
        from config.settings import Config
        self.proxies = Config.PROXY_LIST

    def get_proxy(self):
        return random.choice(self.proxies)
