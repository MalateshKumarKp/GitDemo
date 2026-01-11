from core.api_client import create_payment

def test_api_only():
    resp = create_payment(100)
    assert (resp.status_code if hasattr(resp, 'status_code') else resp['status_code']) == 200
