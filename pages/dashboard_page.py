# Import locator type (By)
from selenium.webdriver.common.by import By

# Import BasePage (your reusable functions)
from .base_page import BasePage

import time


# This class represents the Dashboard page
class DashboardPage(BasePage):


    #  Attendance Locators

    # These are used to read attendance data from the dashboard

    SIGN_IN_VAL = (By.XPATH, "//div[contains(text(),'Sign In')]/following-sibling::div")
    BREAK_VAL = (By.XPATH, "//div[contains(text(),'Break')]/following-sibling::div")
    SIGN_OUT_VAL = (By.XPATH, "//div[contains(text(),'Sign Out')]/following-sibling::div")



    #  Sidebar Navigation Locators


    TASKS_NAV = (By.XPATH, "//span[text()='My Tasks']")
    LEAVES_NAV = (By.XPATH, "//span[text()='Leaves']")
    PERFORM_NAV = (By.XPATH, "//span[text()='Performance']")
    SETTINGS_NAV = (By.XPATH, "//span[text()='Settings']")
    LOGOUT_BTN = (By.XPATH, "//span[text()='Logout']")



    #  Get Attendance Data

    def get_attendance_data(self):
        """
        This method reads attendance values.
        If elements are not found, it will NOT crash.
        """
        try:
            return {
                "Sign In": self.get_text(self.SIGN_IN_VAL),
                "Break": self.get_text(self.BREAK_VAL),
                "Sign Out": self.get_text(self.SIGN_OUT_VAL)
            }
        except:
            return "Could not read attendance stats (Skipping...)"



    #  Navigation Methods


    def go_tasks(self):
        """Click 'My Tasks'"""
        self.click(self.TASKS_NAV)

    def go_leaves(self):
        """Click 'Leaves'"""
        self.click(self.LEAVES_NAV)

    def go_performance(self):
        """Click 'Performance'"""
        self.click(self.PERFORM_NAV)

    def go_settings(self):
        """Click 'Settings'"""
        self.click(self.SETTINGS_NAV)



    #  Logout

    def logout(self):
        """
        Logout using JavaScript click
        (useful when normal click doesn't work)
        """
        self.js_click(self.LOGOUT_BTN)