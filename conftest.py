import pytest
from selenium import webdriver


# ==============================
#  Setup & Teardown Fixture
# ==============================
@pytest.fixture(scope="function")
def driver():

    # Setup → runs before test
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://pai-erp-qa.pineappleai.cloud/login")

    yield driver   # 👉 This sends driver to test

    # Teardown → runs after test
    driver.quit()