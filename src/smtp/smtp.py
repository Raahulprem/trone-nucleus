import smtplib

class SMTPClient:
    def __init__(self, proxy_manager):
        self.proxy_manager = proxy_manager

    def connect(self, mail_server, port):
        proxy = self.proxy_manager.get_proxy()
        print(f"Using proxy: {proxy}")
        
        server = smtplib.SMTP(mail_server, port, timeout=10)
        server.ehlo()
        server.starttls()
        return server

    def verify_email(self, email):
        mail_server = "mx.example.com"
        try:
            server = self.connect(mail_server, 25)
            server.mail("youremail@example.com")
            response = server.rcpt(email)
            server.quit()
            return response[0] == 250
        except Exception as e:
            print(f"SMTP Error: {e}")
            return False
