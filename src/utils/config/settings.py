class Config:
    SMTP_PORT = 25
    SMTP_TIMEOUT = 10
    PROXY_LIST = ["proxy1:port", "proxy2:port", "proxy3:port"]
    RATE_LIMIT_DELAY = (1, 5)  # Random delay between 1 to 5 seconds
