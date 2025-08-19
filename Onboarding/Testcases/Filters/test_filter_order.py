import time
import pytest

# Importing Page Object Model (POM) classes for each page/screen
from Onboarding.Pages.Login_Page import Login
from Onboarding.Pages.Home_Page import Product, Logout
from Onboarding.Pages.Products_Page import View, Visible_Columns_Filter, Products_Variants_Toggle, Filters

# Utility class for logging and reading data from Excel
from Onboarding.Utilities.Utils import utils

# Load test data from Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("Filters")
login_data = result_data[0][:3]
filter = [tuple(row[3:]) for row in result_data if len(row) > 3]

# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")

class TestCase_Products_Variants_Toggle:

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

    @pytest.mark.parametrize("marketplace_mapping, new_tax_float_options, new_tax_float, new_tax_int_options, new_tax_int", filter)
    def test_product_filter(self, marketplace_mapping, new_tax_float_options, new_tax_float, new_tax_int_options, new_tax_int):
        self.filter_mm = Filters.Marketplace_Mapping(self.driver, utils.logger())
        self.filter_mm.marketplace_mapping(marketplace_mapping)
        time.sleep(2)
        self.filter_ntf = Filters.New_Tax_Float(self.driver, utils.logger())
        self.filter_ntf.new_tax_float(new_tax_float_options, new_tax_float)
        time.sleep(2)
        self.filter_nti = Filters.New_Tax_Int(self.driver, utils.logger())
        self.filter_nti.new_tax_int(new_tax_int_options, new_tax_int)
        self.apply = Filters.Apply_Filters(self.driver, utils.logger())
        self.apply.apply_filters()
        time.sleep(2)


    def test_logout(self):
        self.lo = Logout(self.driver)
        self.lo.logout()