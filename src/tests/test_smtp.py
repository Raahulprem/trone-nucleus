import unittest
from email.smtp import SMTPClient
from utils.proxy import ProxyManager

class TestSMTPClient(unittest.TestCase):
    def setUp(self):
        self.proxy_manager = ProxyManager()
        self.smtp_client = SMTPClient(self.proxy_manager)

    def test_verify_email(self):
        email = "test@example.com"
        result = self.smtp_client.verify_email(email)
        self.assertIsInstance(result, bool)
