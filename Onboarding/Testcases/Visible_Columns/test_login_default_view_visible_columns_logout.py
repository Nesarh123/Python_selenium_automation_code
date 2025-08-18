import time
import pytest

# Importing Page Object Model (POM) classes for each page/screen
from Onboarding.Pages.Login_Page import Login
from Onboarding.Pages.Home_Page import Product, Logout
from Onboarding.Pages.Products_Page import View, Visible_Columns_Filter

# Utility class for logging and reading data from Excel
from Onboarding.Utilities.Utils import utils

# Load test data from Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("Visible_Columns")
login_data = result_data[0][:3]
visible_columns = [row[3:] for row in result_data if len(row[3:]) >= 2]

# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")

class TestCase_Visible_Columns:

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

    @pytest.mark.parametrize("view, visible_column_options", visible_columns)
    def test_visible_columns(self, view, visible_column_options):
        time.sleep(5)
        self.sv = View.View_Selection(self.driver, utils.logger())
        self.sv.view_select(view)
        time.sleep(5)
        self.vc = Visible_Columns_Filter(self.driver)
        self.vc.visible_columns_filtered(visible_column_options)
        time.sleep(5)

    def test_logout(self):
        self.lo = Logout(self.driver)
        self.lo.logout()