import time
import pytest

# Importing Page Object Model (POM) classes for each page/screen
from Flow.Pages.Login_Page import Login  # Handles login functionality
from Flow.Pages.Home_Page import Delete, Logout  # Handles everything in the Home Page


# Utility class for logging and reading data from Excel
from Flow.Utilities.Utils import utils

# Load test data from Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("Delete_Order")
login_data = result_data[0][:3]
delete_data = [row[3] for row in result_data if len(row) > 3]


# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")
class TestCase_delete_order:

    def test_login(self):
        # Get login credentials from the first row
        username, password, org_name = login_data

        # Step 1: Login once
        self.lp = Login(self.driver)
        self.lp.get_login(username, password, org_name)
        time.sleep(5)

    # Test is run with each row of Excel data (parameterized)
    @pytest.mark.parametrize("ordername",  delete_data)
    def test_delete_order(self, ordername):
        # Step 2: Deleting the order
        self.delete = Delete(self.driver)
        self.delete.delete_order(ordername)
        time.sleep(5)

    def test_logout(self):
        # Step 3: Logout of the application
        self.lo = Logout(self.driver)
        self.lo.logout()
        time.sleep(5)