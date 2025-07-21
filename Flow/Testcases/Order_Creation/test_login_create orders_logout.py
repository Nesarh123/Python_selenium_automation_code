import time
import pytest

# Importing Page Object Model (POM) classes for each page/screen
from Flow.Pages.Login_Page import Login  # Handles login functionality
from Flow.Pages.Home_Page import Order, Send, DoubleClick, Delete, Logout  # Handles everything in the Home Page
from Flow.Pages.Add_Order import Add_Order  # Handles filling out the Add Order form
from Flow.Pages.Upload_File import UploadFile  # Handles uploading SKU files
from Flow.Pages.Billing_details import Billing  # Handles entering billing information

# Utility class for logging and reading data from Excel
from Flow.Utilities.Utils import utils

# Load test data from an Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("Order_Creation_Without_Logout")


# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")
class TestCase:

    def test_login(self):
        # Get login credentials from the first row
        username = "nesarh24+auto@gmail.com",
        password = "20@Tgurus",
        org_name =  "Test Organization"

        # Step 1: Login once
        self.lp = Login(self.driver)
        self.lp.get_login(username, password, org_name)
        time.sleep(5)

    @pytest.mark.parametrize("project_type", "work_type", "order_name", "order_type", "account_manager", "client_name", "poc_name", "client_work_type", "tat", "ai_editor",
                              "cut_paste", "enable_copyscape", "ai_checker", "no_of_sku", "desc_text", "project_price", "sku_price", "sku_freelancer_price", "word_price",
                              "word_freelancer_price", result_data)
    def test_order_creation(self, project_type, work_type, order_name, order_type, account_manager, client_name, poc_name, client_work_type, tat, ai_editor, cut_paste, enable_copyscape,
                 ai_checker, no_of_sku, desc_text, project_price, sku_price, sku_freelancer_price, word_price, word_freelancer_price):

            # Clean values
            project_price = str(project_price) if project_price and project_price != "None" else ""
            sku_price = str(sku_price) if sku_price and sku_price != "None" else ""
            sku_freelancer_price = str(
            sku_freelancer_price) if sku_freelancer_price and sku_freelancer_price != "None" else ""
            word_price = str(word_price) if word_price and word_price != "None" else ""
            word_freelancer_price = str(
            word_freelancer_price) if word_freelancer_price and word_freelancer_price != "None" else ""

            # Step 2.1: Click Add Order
            self.add = Order(self.driver)
            self.add.click_add_order()
            time.sleep(5)

            # Step 2.2: Fill Order Form
            self.order = Add_Order(self.driver)
            self.order.add_order(project_type, work_type, order_name, order_type, account_manager, client_name, poc_name, client_work_type, tat, desc_text, ai_editor, cut_paste,
                                 enable_copyscape, ai_checker, no_of_sku)
            time.sleep(2)

            # Step 2.3: Upload SKU File
            self.upload = UploadFile(self.driver)
            self.upload.uploadfile(project_type)
            time.sleep(5)

            # Step 2.4: Billing Info
            self.bill = Billing(self.driver)
            self.bill.price(project_type, project_price, sku_price, sku_freelancer_price, word_price, word_freelancer_price)
            time.sleep(2)

    def test_logout(self):
        # Step 3: Logout once after all orders
        self.logout = Logout(self.driver)
        self.logout.logout()
        time.sleep(2)