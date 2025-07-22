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


# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")
class TestCase_delete_order:

    # Test is run with each row of Excel data (parameterized)
    @pytest.mark.parametrize(
        ("username", "password", "org_name", "ordername"),
        result_data
    )
    def test_delete_order(self, username, password, org_name, ordername):

        # Step 1: Login to the application
        self.li = Login(self.driver)
        self.li.get_login(username, password, org_name)
        time.sleep(5)  # Wait for dashboard to load after login

        # Step 2: Deleting the order
        self.delete = Delete(self.driver)
        self.delete.delete_order(ordername)
        time.sleep(5)

        # Step 3: Logout of the application
        self.lo = Logout(self.driver)
        self.lo.logout()
        time.sleep(5)