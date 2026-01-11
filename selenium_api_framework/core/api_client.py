import json
try:
    import requests
    REQUESTS_AVAILABLE = True
except Exception:
    REQUESTS_AVAILABLE = False

from core.config import API_URL

LAST_PAYMENT_ID = None

class MockResponse:
    def __init__(self, status_code=200, payload=None):
        self.status_code = status_code
        self._payload = payload or {}

    def json(self):
        return self._payload

def create_payment(amount):
    global LAST_PAYMENT_ID
    payload = {"amount": amount, "currency": "INR", "method": "CARD"}
    if REQUESTS_AVAILABLE:
        try:
            resp = requests.post(API_URL, json=payload, timeout=5)
            try:
                LAST_PAYMENT_ID = resp.json().get('payment_id')
            except Exception:
                LAST_PAYMENT_ID = 'mock_pay_123'
            return resp
        except Exception as e:
            print('[warning] requests failed, using mock response:', e)
            LAST_PAYMENT_ID = 'mock_pay_123'
            return MockResponse(200, {'payment_id': LAST_PAYMENT_ID})
    else:
        LAST_PAYMENT_ID = 'mock_pay_123'
        return MockResponse(200, {'payment_id': LAST_PAYMENT_ID})
