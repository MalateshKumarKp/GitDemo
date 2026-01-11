import pytest
from core.api_client import create_payment, LAST_PAYMENT_ID
from core.driver_factory import get_driver
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_payment_ui_and_api_flow():
    resp = create_payment(500)
    assert (resp.status_code if hasattr(resp, 'status_code') else resp['status_code']) == 200

    # prepare driver
    driver = get_driver()
    driver.get('https://example.com')

    login = LoginPage(driver)
    login.login('admin', 'password123')

    dashboard = DashboardPage(driver)
    dashboard.open_payment()

    ui_payment_id = driver.find_element('id', 'payment-id').text
    assert ui_payment_id == (LAST_PAYMENT_ID or 'mock_pay_123')
