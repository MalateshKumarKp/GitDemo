try:
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service as ChromeService
    from webdriver_manager.chrome import ChromeDriverManager
    SELENIUM_AVAILABLE = True
except Exception:
    SELENIUM_AVAILABLE = False

from core.mock_driver import MockDriver

def get_driver():
    if SELENIUM_AVAILABLE:
        try:
            driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
            driver.maximize_window()
            return driver
        except Exception as e:
            print('[warning] Selenium present but driver creation failed:', e)
            return MockDriver()
    else:
        print('[info] Selenium not available, using MockDriver')
        return MockDriver()
