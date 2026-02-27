from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    EMAIL_FIELD = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_FIELD = (By.CSS_SELECTOR, "input[type='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, ".login-button.w-button")

    def __init__(self, driver):
        super().__init__(driver)

    def open_login_page(self):
        self.driver.get("https://soft.reelly.io")

    def login(self, email, password):
        self.input_text(self.EMAIL_FIELD, email)
        self.input_text(self.PASSWORD_FIELD, password)
        self.click(self.LOGIN_BUTTON)
        # Remove or fix this line:
        # self.wait_for_title_contains("Dashboard")
