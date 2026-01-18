import time
import random

class RateLimiter:
    @staticmethod
    def delay():
        from config.settings import Config
        delay = random.uniform(*Config.RATE_LIMIT_DELAY)
        print(f"Delaying for {delay:.2f} seconds...")
        time.sleep(delay)
