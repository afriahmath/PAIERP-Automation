import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
import time


def test_employee_full_navigation_flow():


    #  Step 0: Open Browser

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://pai-erp-qa.pineappleai.cloud/login")


    try:

        #  Step 1: Login

        login_page = LoginPage(driver)
        login_page.login("PAI221", "j#H79Qm3z%")

        print("\n[STEP 1] Logged in successfully")

        # Wait for dashboard to load (temporary wait)
        time.sleep(3)



        #  Step 2: Get Attendance Data

        dashboard = DashboardPage(driver)

        stats = dashboard.get_attendance_data()
        print(f"[STEP 2] Attendance Data: {stats}")



        #  Step 3: Logout

        print("[STEP 3] Logging out...")
        dashboard.logout()

        time.sleep(2)



        #  Step 4: Verify Logout

        assert "login" in driver.current_url.lower()

        print("[FINAL] Test Completed Successfully")


    except Exception as e:
        print(f"[ERROR] Test failed: {e}")
        pytest.fail(f"Navigation failed: {e}")


    finally:

        #  Close Browser

        driver.quit()