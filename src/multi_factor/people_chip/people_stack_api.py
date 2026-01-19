import requests

class PeopleStackAPI:
    BASE_URL = 'https://peoplestack-pa.clients6.google.com/$rpc/peoplestack.PeopleStackAutocompleteService/Lookup'
    HEADERS = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'authorization': 'SAPISIDHASH 1737162493_1b928aa59a7d5962c092a1f9e7d00c768d216143 SAPISID1PHASH 1737162493_1b928aa59a7d5962c092a1f9e7d00c768d216143 SAPISID3PHASH 1737162493_1b928aa59a7d5962c092a1f9e7d00c768d216143',
        'content-type': 'application/json+protobuf',
        'cookie': 'AEC=AZ6Zc-X9WRQhDHG8WZ7LTHpisrZmODeISKr6hgUCKIHmQPUOb_oL6xZcFZg;',
        'origin': 'https://docs.google.com',
        'referer': 'https://docs.google.com/',
        'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
        'x-goog-api-key': 'AIzaSyBpa8DlAVbnBsgTphEHO_YL7uokzq4vqns',
        'x-goog-authuser': '0',
        'x-user-agent': 'grpc-web-javascript/0.1'
    }

    @staticmethod
    def _build_payload(emails):
        return [141, [1], [[email] for email in emails]]

    @classmethod
    def lookup(cls, emails):
        payload = cls._build_payload(emails)
        response = requests.post(cls.BASE_URL, headers=cls.HEADERS, json=payload)
        return response.status_code, response.text


