import re
import dns.resolver

class EmailValidator:
    EMAIL_REGEX = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"

    @staticmethod
    def is_valid_format(email):
        return re.match(EmailValidator.EMAIL_REGEX, email) is not None

    @staticmethod
    def get_mx_record(domain):
        try:
            answers = dns.resolver.resolve(domain, "MX")
            return sorted([answer.exchange.to_text() for answer in answers])
        except Exception as e:
            print(f"MX Lookup Error: {e}")
            return []
