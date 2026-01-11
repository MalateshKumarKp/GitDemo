class DashboardPage:
    def __init__(self, driver):
        self.driver = driver

    def open_payment(self):
        self.driver.find_element('id', 'payment-menu').click()
