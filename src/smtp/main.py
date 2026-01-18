from email.smtp import SMTPClient
from utils.proxy import ProxyManager
from config.settings import Config

def main():
    proxy_manager = ProxyManager()
    smtp_client = SMTPClient(proxy_manager)

    email = "test@example.com"
    result = smtp_client.verify_email(email)
    print(f"Email verification result for {email}: {result}")

if __name__ == "__main__":
    main()
