import time
import pytest

# Importing Page Object Model (POM) classes for each page/screen
from Onboarding.Pages.Login_Page import Login
from Onboarding.Pages.Home_Page import Product, Logout
from Onboarding.Pages.Products_Page import Product_Table, Organization, View

# Utility class for logging and reading data from Excel
from Onboarding.Utilities.Utils import utils

# Load test data from Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("View")
login_data = result_data[0][:3]
view_select = [row[3:] for row in result_data if len(row[3:]) == 3]

# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")

class TestCase_Update_View:

    def test_login(self):

        # Get login credentials from the first row
        username, password, org_name = login_data

        # Step 1: Login once
        self.lp = Login(self.driver)
        self.lp.perform_login(username, password, org_name)
        time.sleep(5)

    def test_product_page(self):
        # Step 2: Go to the Product Page
        self.prod = Product(self.driver)
        self.prod.product()
        time.sleep(5)  # Wait for dashboard to load after clicking on the dashboard

    @pytest.mark.parametrize("view, view_name, view_options", view_select)
    def test_update_view(self, view, view_name, view_options):
        time.sleep(5)
        self.uv = View.View_Updation(self.driver, utils.logger())
        self.uv.update_existing_view(view, view_name, view_options)

    def test_logout(self):
        self.lo = Logout(self.driver)
        self.lo.logout()