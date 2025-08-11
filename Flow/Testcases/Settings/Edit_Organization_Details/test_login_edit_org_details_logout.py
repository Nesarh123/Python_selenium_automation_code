import time
import pytest


# Importing Page Object Model (POM) classes for each page/screen
from Flow.Pages.Login_Page import Login  # Handles login functionality
from Flow.Pages.Settings_Page import Personal_And_Organizations  # Handles everything in the Home Page
from Flow.Pages.Home_Page import Logout


# Utility class for logging and reading data from Excel
from Flow.Utilities.Utils import utils

# Load test data from Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("User_Invite")

# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")
class TestCase_delete_order:

    # Test is run with each row of Excel data (parameterized)
    @pytest.mark.parametrize(
        ("username", "password", "org_name", "email", "google_or_email", "user_role"),
        result_data
    )
    def test_invite_user(self, username, password, org_name, email, google_or_email, user_role):

        # Step 1: Login to the application
        self.li = Login(self.driver)
        self.li.get_login(username, password, org_name)
        time.sleep(5)  # Wait for dashboard to load after login

        #Step 2: Invite the user
        self.invite = Personal_And_Organizations.Organization_Page.Teams(self.driver, utils.logger())
        self.invite.invite_user_to_organization(email, google_or_email, user_role)

        # Step 3: Logout of the application
        self.lo = Logout(self.driver)
        self.lo.logout()
        time.sleep(5)
