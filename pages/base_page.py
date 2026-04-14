# Import required Selenium tools
from selenium.webdriver.support.ui import WebDriverWait   # Used to wait for elements
from selenium.webdriver.support import expected_conditions as EC  # Conditions like clickable, visible


# This is a base class (common functions for all pages)
class BasePage:

    # This runs when the class is created
    def __init__(self, driver):
        self.driver = driver  # Store browser driver
        self.wait = WebDriverWait(driver, 15)  # Wait up to 15 seconds for elements

    # Find an element on the page
    def find(self, locator):
        # Wait until the element is present in DOM
        return self.wait.until(EC.presence_of_element_located(locator))

    # Click on an element
    def click(self, locator):
        # Wait until element is clickable, then click
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    # Type text into an input field
    def set_text(self, locator, text):
        element = self.find(locator)  # Find the element
        element.clear()  # Clear existing text
        element.send_keys(text)  # Type new text

    # Get text from an element (like labels, messages)
    def get_text(self, locator):
        return self.find(locator).text

    # Click using JavaScript (used when normal click fails)
    def js_click(self, locator):
        element = self.find(locator)  # Find element
        # Use JavaScript to click the element
        self.driver.execute_script("arguments[0].click();", element)