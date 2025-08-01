import time
import pytest
import pytest_check as check

# Importing Page Object Model (POM) classes for each page/screen
from Flow.Pages.Login_Page import Login  # Handles login functionality
from Flow.Pages.Home_Page import Order, Resume_Order  # Handles everything in the Home Page
from Flow.Pages.Add_Order import Add_Order  # Handles filling out the Add Order form
from Flow.Pages.Upload_File import UploadFile  # Handles uploading SKU files
from Flow.Pages.Billing_details import Billing  # Handles entering billing information


# Utility class for logging and reading data from Excel
from Flow.Utilities.Utils import utils

# Load test data from Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("Resume_Order")


# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")
class TestCase_hold_order():

    # Test is run with each row of Excel data (parameterized)
    @pytest.mark.parametrize(
        ("username", "password", "org_name", "project_type", "work_type", "order_name", "order_type", "account_manager", "client_name", "poc_name", "client_work_type", "tat", "ai_editor",
         "cut_paste" , "enable_copyscape", "ai_checker", "no_of_sku", "desc_text", "project_price", "sku_price", "sku_freelancer_price", "word_price", "word_freelancer_price",
         "ordername"),
        result_data
    )
    def test_hold_order(self, username, password, org_name, project_type, work_type, order_name, order_type, account_manager, client_name, poc_name, client_work_type, tat, ai_editor,
                   cut_paste, enable_copyscape, ai_checker, no_of_sku,desc_text, project_price, sku_price, sku_freelancer_price, word_price, word_freelancer_price, ordername):

        # Step 1: Login to the application
        self.lp = Login(self.driver)
        self.lp.get_login(username, password, org_name)
        time.sleep(5)  # Wait for dashboard to load after login

        # Step 2: Click "Add Order" button
        self.add = Order(self.driver)
        self.add.click_add_order()
        time.sleep(5)  # Wait for Add Order form to load

        # Step 3: Fill out and submit order creation form
        self.order = Add_Order(self.driver)
        self.order.add_order(
            project_type, work_type, order_name, order_type,
            account_manager, client_name, poc_name,
            client_work_type, tat, desc_text,
            ai_editor, cut_paste, enable_copyscape, ai_checker, no_of_sku
        )
        time.sleep(5)  # Wait for next screen transition

        # Step 4: Upload SKU file
        #For now we need to manually, download the file, make some changes and then provide the location of the file
        self.upload = UploadFile(self.driver)
        self.upload.uploadfile(project_type)
        time.sleep(5) # Wait for upload confirmation

        # Step 5: Enter billing details and proceed
        self.bill = Billing(self.driver)
        self.bill.price(project_type, project_price, sku_price, sku_freelancer_price, word_price, word_freelancer_price)
        time.sleep(5) # Wait for next page transition

        # Step 6: Resuming the order
        self.resume = Resume_Order(self.driver)
        self.resume.resume_order(ordername)
        try:
            success_message_element = self.resume.helper.assert_success_message()
            check.is_true(success_message_element.is_displayed(), "Success message should be visible after resuming the order")
        except Exception as e:
            check.fail(f"Exception occurred while verifying success message: {e}")
            time.sleep(5)