import time
import pytest


# Importing Page Object Model (POM) classes for each page/screen
from Onboarding.Pages.Login_Page import Login
from Onboarding.Pages.Home_Page import Product
from Onboarding.Pages.Products_Page import Product_Table, Organization
from Onboarding.Pages.Home_Page import Logout

# Utility class for logging and reading data from Excel
from Onboarding.Utilities.Utils import utils

# Load test data from Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("Select_Marketplace")

# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")

class TestCase_Marketplace_View:
    @pytest.mark.parametrize(
        ("username", "password", "org_name", "marketplace"), result_data)

    def test_marketplace(self, username, password, org_name, marketplace):

        # Step 1: Login to the application
        self.lp = Login(self.driver)
        self.lp.perform_login(username, password, org_name)
        time.sleep(5)  # Wait for dashboard to load after login

        # Step 2: Go to the Product Page
        self.prod = Product(self.driver)
        self.prod.product()
        time.sleep(5)  # Wait for dashboard to load after clicking on the dashboard

        #Step 3: Click on the marketplace page and select the marketplace
        self.marketplace = Organization(self.driver)
        self.marketplace.organization_for_marketplace_view(marketplace)
        time.sleep(5)

        # Step 3: Logout of the application
        self.lo = Logout(self.driver)
        self.lo.logout()

