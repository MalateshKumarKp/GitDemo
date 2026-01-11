import pytest
import json
from core.api_client import create_payment

with open('data/payments.json') as f:
    test_data = json.load(f)

@pytest.mark.parametrize('case', test_data)
def test_create_payment_parametrized(case):
    resp = create_payment(case['amount'])
    status = resp.status_code if hasattr(resp, 'status_code') else resp['status_code']
    assert status == case['expected_status']
