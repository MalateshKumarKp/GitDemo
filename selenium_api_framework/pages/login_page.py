# simple POM for login
class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def login(self, user, pwd):
        # For MockDriver, this simply simulates typing and clicking
        el_user = self.driver.find_element('id', 'username')
        el_user.send_keys(user)
        el_pwd = self.driver.find_element('id', 'password')
        el_pwd.send_keys(pwd)
        self.driver.find_element('id', 'login-btn').click()
