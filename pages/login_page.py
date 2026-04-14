# Import locator type
from selenium.webdriver.common.by import By

# Import BasePage (common reusable methods)
from .base_page import BasePage


# This class represents the Login Page
class LoginPage(BasePage):


    #  Locators (Finding elements)


    USERNAME_FIELD = (By.XPATH, "//input[@aria-label='Employee ID']")
    PASSWORD_FIELD = (By.XPATH, "//input[@aria-label='Password']")
    LOGIN_BUTTON = (By.CLASS_NAME, "welcome-login-btn")



    #  Login Action

    def login(self, username, password):
        """
        This method performs login steps:
        1. Enter username
        2. Enter password
        3. Click login button
        """

        # Type username
        self.set_text(self.USERNAME_FIELD, username)

        # Type password
        self.set_text(self.PASSWORD_FIELD, password)

        # Click login button
        self.click(self.LOGIN_BUTTON)