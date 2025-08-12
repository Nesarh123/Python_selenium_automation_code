import time
import pytest
from Flow.Pages.Assign_Users import Assignee

# Importing Page Object Model (POM) classes for each page/screen
from Flow.Pages.Login_Page import Login  # Handles login functionality
from Flow.Pages.Single_SKU_Viewer import Single_Viewer, Edit_Single_View
from Flow.Pages.Submit_For_Production import Submit
from Flow.Pages.Home_Page import Logout, DoubleClick

# Utility class for logging and reading data from Excel
from Flow.Utilities.Utils import utils

# Load test data from Excel file and Sheet1 into result_data list
# Each row from Excel is passed as parameters to the test
result_data = utils.get_test_data("Edit_Single_SKU")

# Base test class using PyTest's fixture for setup
@pytest.mark.usefixtures("setup")
class TestCase_Edit_SKU_In_Single_View:

    # Test is run with each row of Excel data (parameterized)
    @pytest.mark.parametrize(("username", "password", "org_name", "order_name", "flow_type", "role", "role_tat", "specific_date", "specific_tat_i", "specific_date_i",
                              "role_assignee_user", "number_of_tasks", "description", "style_note", "material_and_core", "size_and_fit", "product_display_name",
                              "list_view_name", "comments", "product_name", "occasion", "sleeve_length", "neck", "add_ons", "top_fabric", "bottom_fabric",
                              "bottom_type", "top_type", "bottom_pattern", "top_pattern", "body_or_garment", "brand_name", "gender", "usage", "quantity", "price",
                              "bottom_closure_options", "wash_care", "sustainable", "character", "multipack_set_options", "discount"), result_data)

    def test_edit_single_view_sku(self, username, password, org_name, order_name, flow_type, role, role_tat, specific_date, specific_tat_i, specific_date_i,
                                  role_assignee_user, number_of_tasks, description, style_note, material_and_core, size_and_fit, product_display_name, list_view_name,
                                  comments, product_name, occasion, sleeve_length, neck, add_ons, top_fabric, bottom_fabric, bottom_type, top_type, bottom_pattern,
                                  top_pattern, body_or_garment, brand_name, gender, usage, quantity, price, bottom_closure_options, wash_care, sustainable, character,
                                  multipack_set_options, discount):

        # Step 1: Login to the application
        self.li = Login(self.driver)
        self.li.login(username, password, org_name)
        time.sleep(5)  # Wait for dashboard to load after login

        # Step 2: Double Click on a particular order
        self.doubleclick = DoubleClick(self.driver)
        self.doubleclick.double_clicked(order_name)
        time.sleep(5)

        # # Step 3: Assign the task to the user
        # self.assign = Assignee(self.driver)
        # self.assign.assigning(flow_type, role, role_tat, specific_date, specific_tat_i, specific_date_i, role_assignee_user, number_of_tasks)
        # time.sleep(5) # Wait for SKU Viewer to reload

        #Step 4: Click on Edit icon in the Single SKU Viewer
        self.edit = Edit_Single_View(self.driver)
        self.edit.edit_single_view()

        #Step 5: Edit the mandatory attributes of the single sku
        self.ma = Single_Viewer.Mandatory_Attributes.Edit_Mandatory_Attributes(self.driver, utils.logger())
        self.ma.edit_mandatory_attributes (description, style_note, material_and_core, size_and_fit, product_display_name, list_view_name, comments,product_name,
                                            occasion, sleeve_length, neck, add_ons, top_fabric, bottom_fabric,
                                            bottom_type, top_type, bottom_pattern, top_pattern, body_or_garment,
                                            brand_name, gender, usage,
                                            quantity, price)

        #Step 6: Edit the optional attributes of the single sku
        self.oa = Single_Viewer.Optional_Attributes.Edit_Optional_Attributes(self.driver, utils.logger())
        self.oa.edit_optional_attributes(bottom_closure_options, wash_care, sustainable, character, multipack_set_options, discount)

        #Step 7: Logout of the application
        self.lo = Logout(self.driver)
        self.lo.logout()
