import time
import pytest

# Importing Page Object Model (POM) classes for each page/screen
from Flow.Pages.Login_Page import Login  # Handles login functionality
from Flow.Pages.Home_Page import Filters  # Handles everything in the Home Page
from Flow.Pages.Add_Order import Add_Order  # Handles filling out the Add Order form
from Flow.Pages.Upload_File import UploadFile  # Handles uploading SKU files
from Flow.Pages.Billing_details import Billing  # Handles entering billing information
from Flow.Pages.Filters_Page import Order_Name, Client_Name, Apply_Filter, Filters_Logic  # Handles everything in the Filter Page


# Utility class for logging and reading data from Excel
from Flow.Utilities.Utils import utils

# Load test data from Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("Filter")


# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")
class TestCase_Filter:

    # Test is run with each row of Excel data (parameterized)
    @pytest.mark.parametrize(
        ("username", "password", "org_name", "type_order_name", "text_order_name", "type_client_name", "text_client_name", "type_of_project", "type_of_work",
         "name_account_manager", "type_of_request", "text_field_request", "date_order_placed_at", "date_tat", "status_type", "billing_type", "project_total_type",
         "text_field_total_project_billing", "project_estimated_type", "text_field_estimated_project_billing"),
        result_data
    )
    def test_filter_orders(self, username, password, org_name, type_order_name, text_order_name, type_client_name, text_client_name, type_of_project, type_of_work,
                           name_account_manager, type_of_request, text_field_request, date_order_placed_at, date_tat, status_type, billing_type, project_total_type,
                           text_field_total_project_billing, project_estimated_type, text_field_estimated_project_billing):

        # Step 1: Login to the application
        self.lp = Login(self.driver)
        self.lp.get_login(username, password, org_name)
        time.sleep(5)  # Wait for dashboard to load after login

        # # Step 2: Click "Add Order" button
        # self.add = Order(self.driver)
        # self.add.click_add_order()
        # time.sleep(5)  # Wait for Add Order form to load
        #
        # # Step 3: Fill out and submit order creation form
        # self.order = Add_Order(self.driver)
        # self.order.add_order(
        #     project_type, work_type, order_name, order_type,
        #     account_manager, client_name, poc_name,
        #     client_work_type, tat, desc_text,
        #     ai_editor, cut_paste, enable_copyscape, ai_checker, no_of_sku
        # )
        # time.sleep(5)  # Wait for next screen transition
        #
        # # Step 4: Upload SKU file
        # #For now we need to manually, download the file, make some changes and then provide the location of the file
        # self.upload = UploadFile(self.driver)
        # self.upload.uploadfile(project_type)
        # time.sleep(5) # Wait for upload confirmation
        #
        # # Step 5: Enter billing details and proceed
        # self.bill = Billing(self.driver)
        # self.bill.price(project_type, project_price, sku_price, sku_freelancer_price, word_price, word_freelancer_price)
        # time.sleep(5) # Wait for next page transition

        # Step 6: Filtering the order
        self.fp = Filters_Logic(self.driver)
        self.fp.filters_logic(type_order_name, text_order_name, type_client_name, text_client_name, type_of_project, type_of_work, name_account_manager,
                              type_of_request, text_field_request, date_order_placed_at, date_tat, status_type, billing_type, project_total_type,
                              text_field_total_project_billing, project_estimated_type, text_field_estimated_project_billing)
        time.sleep(5)