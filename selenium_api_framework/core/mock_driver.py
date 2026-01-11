import time

class MockElement:
    def __init__(self, text=""):
        self.text = text

    def send_keys(self, val):
        self.text = val

    def click(self):
        pass

class MockDriver:
    def __init__(self):
        self.storage = {}

    def maximize_window(self):
        pass

    def get(self, url):
        pass

    def find_element(self, by, locator):
        # Return payment-id element when requested
        if locator == "payment-id":
            return MockElement(text=self.storage.get("payment_id", "mock_pay_123"))
        return MockElement()

    def execute_script(self, script):
        return None

    def quit(self):
        pass
