import time
import pytest

# Importing Page Object Model (POM) classes for each page/screen
from Onboarding.Pages.Login_Page import Login
from Onboarding.Pages.Home_Page import Product
from Onboarding.Pages.Products_Page import Visible_Columns_Filter

# Utility class for logging and reading data from Excel
from Onboarding.Utilities.Utils import utils

# Load test data from Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("Onboard")

# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")

class TestCase_Onboard:
    @pytest.mark.parametrize(
        ("username", "password"), result_data)

    def test_onboard(self, username, password):

        # Step 1: Login to the application
        self.lp = Login(self.driver)
        self.lp.get_login(username, password)
        time.sleep(5)  # Wait for dashboard to load after login

        # Step 2: Go to the Product Page
        self.prod = Product(self.driver)
        self.prod.product()
        time.sleep(5)  # Wait for dashboard to load after clicking on the dashboard

        # Step 3: Click on the cancel button
        self.cancel = Visible_Columns_Filter(self.driver)
        self.cancel.click_cancel_button()
        time.sleep(5)

        