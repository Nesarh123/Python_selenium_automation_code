# Import required modules
import logging
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils

# Order class handles interactions on the main order listing page, specifically for adding a new order.
class Order(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver      # Assign driver for local use in this class

    # ----- LOCATOR -----
    # XPath to locate the 'Add Order' button on the page
    add_order = "//button[@type = 'button']//span[text() = 'Add Order']"

    # ----- WAIT METHOD -----
    def wait_add_order(self):
        """
        Waits until the 'Add Order' button becomes clickable.
        Prevents script failure due to timing or loading issues.
        """
        self.wait_for_clickability_of_element(By.XPATH, self.add_order)

    # ----- GETTER METHOD -----
    def get_add_order(self):
        """
        Returns the WebElement of the 'Add Order' button.
        Used for performing click or visibility actions.
        """
        return self.driver.find_element(By.XPATH, self.add_order)

    # ----- ACTION METHOD -----
    def click_add_order(self):
        """
        Performs click action on the 'Add Order' button.
        Logs the action for reporting/debugging purposes.
        """
        self.get_add_order().click()
        self.logs.info("Clicked on Add Order")

# The Send class is responsible for handling notification-related actions,
# specifically clicking the "Send Notification" button in the UI.
class Send(baseclass):
    # Initialize logger to track actions and debugging information
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: initializes the WebDriver and inherits base utility methods
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # ----- LOCATOR -----
    # XPath to locate the 'Send Notification' button
    send_button = "//span[@class='send-notification-btn']"

    # ----- WAIT METHOD -----
    def wait_send_button(self):
        """
        Waits until the 'Send' button is clickable.
        Prevents interaction errors due to slow loading or animations.
        """
        self.wait_for_clickability_of_element(By.XPATH, self.send_button)

    # ----- GETTER METHOD -----
    def get_send_button(self):
        """
        Retrieves the WebElement for the 'Send' button.
        """
        return self.driver.find_element(By.XPATH, self.send_button)

    # ----- ACTION METHOD -----
    def send(self):
        """
        Clicks the 'Send' button to trigger the notification action.
        Logs the action for traceability in test execution reports.
        """
        self.wait_send_button()
        self.get_send_button().click()
        self.logs.info("Send Button Clicked")

class DoubleClick(baseclass):

    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class

    double_click = "//tbody/tr[2]/td"

    def wait_double_click(self, name_order):
        self.wait_for_clickability_of_element(By.XPATH, self.double_click.format(name_order))

    def get_double_click(self, name_order):
        return self.driver.find_element(By.XPATH, self.double_click.format(name_order))

    def double_clicked(self, name_order):
        """Double-click on the tab"""
        self.wait_double_click(name_order)
        dc = self.get_double_click(name_order)
        ActionChains(self.driver).double_click(dc).perform()
        self.logs.info("Clicked the tab")

class Reusable_Methods(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class

    # XPath locators for various elements involved in the delete operation
    particular_order = "//span[@class='capitalize'][normalize-space()='{}']"  # Placeholder-based XPath for locating a specific order by name
    options_button = "(//span[@class='material-symbols-sharp options-icon'][normalize-space()='more_vert'])"  # XPath for locating all three-dot options buttons
    success_message = "//div[@class = 'description-success']"  # XPath to locate the success message after an action like delete

    # Wait until the specific order name is clickable
    def wait_particular_order(self, ordername):
        self.wait_for_clickability_of_element(By.XPATH, self.particular_order.format(ordername))

    # Wait until the options (three-dot) button is clickable
    def wait_options_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.options_button)

    # Wait until the success message is visible after deletion
    def wait_success_message(self):
        self.wait_for_visibility_of_element(By.XPATH, self.success_message)

    # Get the WebElement representing the specific order by name
    def get_particular_order(self, ordername):
        return self.driver.find_element(By.XPATH, self.particular_order.format(ordername))

    # Get all WebElements of the options buttons (for all orders)
    def get_options_button(self):
        return self.driver.find_elements(By.XPATH, self.options_button)

    # Get the success message WebElement after deletion
    def get_success_message(self):
        return self.driver.find_element(By.XPATH, self.success_message)

    # Click the options button next to the specific order name
    def click_options_button(self, ordername):
        # Ensure options and the specific order are ready to interact with
        self.wait_options_button()
        self.wait_particular_order(ordername)

        # Iterate through all options buttons and click the one for the visible matching order
        for option in self.get_options_button():
            if self.get_particular_order(ordername).is_displayed():
                option.click()
                break
        self.logs.info("Options Button Clicked")

    # Assert the success message is displayed to confirm the action completed
    def assert_success_message(self):
        self.wait_success_message()  # Wait for confirmation message
        assert self.get_success_message().is_displayed()  # Verify the message is visible
        self.logs.info("Assertion is successful")

class Delete(baseclass):

    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.helper = Reusable_Methods(driver)  # Create instance to reuse common methods like wait/assert

    # XPath locators for elements involved in the delete flow
    delete_button = "//span[normalize-space()='Delete']"  # XPath for the 'Delete' option in the dropdown
    ok_button = "//span[normalize-space()='OK']"  # XPath for the 'OK' button in the confirmation popup

    # Wait until the delete button is clickable
    def wait_delete_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.delete_button)

    # Wait until the OK button in the confirmation dialog is clickable
    def wait_ok_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.ok_button)

    # Locate and click the Delete button
    def get_delete_button(self):
        return self.driver.find_element(By.XPATH, self.delete_button).click()

    # Locate and click the OK button (confirmation action)
    def get_ok_button(self):
        return self.driver.find_element(By.XPATH, self.ok_button).click()

    # Combined method to wait and click on the Delete button
    def click_delete_button(self):
        self.wait_delete_button()  # Ensure the Delete button is clickable
        self.get_delete_button()  # Click the Delete button
        self.logs.info("Delete Button Clicked")

    # Combined method to wait and click on the OK button to confirm deletion
    def click_ok_button(self):
        self.wait_ok_button()  # Ensure the OK button is clickable
        self.get_ok_button()  # Click the OK button
        self.logs.info("OK Button Clicked")

    # High-level method to perform the full delete action for a given order
    def delete_order(self, ordername):
        self.helper.click_options_button(ordername)  # Open the options menu for the specific order
        self.click_delete_button()  # Click the Delete option from the dropdown
        self.click_ok_button()  # Confirm deletion in the popup
        self.helper.assert_success_message()  # Validate that a success message is shown
        self.logs.info("Order is deleted")  # Log the deletion action

class Hold(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.helper = Reusable_Methods(driver)  # Create instance of Reusable_Methods to reuse wait/assert logic

    # XPath locator for the 'Hold' button in the options dropdown
    hold_button = "//span[normalize-space()='Hold']"

    # Wait until the Hold button is clickable on the DOM
    def wait_hold_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.hold_button)

    # Get the WebElement for the Hold button
    def get_hold_button(self):
        return self.driver.find_element(By.XPATH, self.hold_button)

    # Wait and click the Hold button, log the action
    def click_hold_button(self):
        self.wait_hold_button()              # Ensure the button is ready to interact with
        self.get_hold_button().click()       # Click the Hold button
        self.logs.info("Hold Button Clicked")

    # High-level method to put a specific order on hold
    def hold_order(self, ordername):
        try:
            self.helper.click_options_button(ordername)  # Open the options dropdown for the specified order
            self.click_hold_button()                     # Click the Hold option
            self.helper.assert_success_message()         # Verify success message after action
            self.logs.info("The order is on hold")       # Log the success
        except Exception:
            self.logs.error("There is an exception while holding the order")  # Log any errors
            raise  # Re-raise the exception to fail the test or notify calling logic

class Resume_Order(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.helper = Reusable_Methods(driver)  # Reuse wait/assert methods from Reusable_Methods
        self.helper_hold = Hold(self.driver)  # Reuse hold button logic from Hold class

    # XPath locator for the 'Resume' button in the options menu
    resume_button = "//span[normalize-space()='Resume']"

    # Wait until the Resume button is clickable
    def wait_resume_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.resume_button)

    # Get the WebElement of the Resume button
    def get_resume_button(self):
        return self.driver.find_element(By.XPATH, self.resume_button)

    # Wait for and click the Resume button
    def click_resume_button(self):
        self.wait_resume_button()             # Wait until the Resume button is clickable
        self.get_resume_button().click()      # Click the Resume button
        self.logs.info("Resume Button Clicked")

    # High-level method to resume a specific order
    def resume_order(self, ordername):
        try:
            self.helper.click_options_button(ordername)       # Open options for the specified order
            self.helper_hold.click_hold_button()              # Temporarily put the order on hold
            self.helper.click_options_button(ordername)       # Re-open options after holding the order
            self.click_resume_button()                        # Click Resume to continue the order
            self.helper.assert_success_message()              # Assert that the success message is visible
        except Exception:
            self.logs.error("There is an exception while resuming the order")  # Log if any error occurs
            raise  # Re-raise the exception for upstream handling or test failure

class Filters(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class


    # XPath locator for the 'Resume' button in the options menu
    select_filter = "//div[@class='header-button-wrapper ']"

    select_tat = "//span[contains(text(),'TAT')]"
    select_status = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Status')]"
    select_billing_type = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Billing Type')]"
    select_total_project_billing = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Total Project Billing')]"
    select_estimated_project_billing = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Estimated Project Billing')]"


    # Wait methods to ensure each element is clickable before interacting
    def wait_filter(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_filter)

    def wait_tat(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_tat)

    def wait_status(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_status)

    def wait_billing_type(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_billing_type)

    def wait_total_project_billing(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_total_project_billing)

    def wait_estimated_project_billing(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_estimated_project_billing)

    # Getter methods to locate the actual filter field WebElements
    def get_filter(self):
        return self.driver.find_element(By.XPATH, self.select_filter)

    def get_tat(self):
        return self.driver.find_element(By.XPATH, self.select_tat)

    def get_status(self):
        return self.driver.find_element(By.XPATH, self.select_status)

    def get_billing_type(self):
        return self.driver.find_element(By.XPATH, self.select_billing_type)

    def get_total_project_billing(self):
        return self.driver.find_element(By.XPATH, self.select_total_project_billing)

    def get_estimated_project_billing(self):
        return self.driver.find_element(By.XPATH, self.select_estimated_project_billing)

    # Click actions for each filter field
    def click_filter(self):
        self.wait_filter()
        self.get_filter().click()
        self.logs.info("Filter Button Clicked")


    def click_tat(self):
        self.wait_tat()
        self.get_tat().click()
        self.logs.info("Tat Button Clicked")

    def click_status(self):
        self.wait_status()
        self.get_status().click()
        self.logs.info("Status Button Clicked")

    def click_billing_type(self):
        self.wait_billing_type()
        self.get_billing_type().click()
        self.logs.info("Billing Type Button Clicked")

    def click_total_project_billing(self):
        self.wait_total_project_billing()
        self.get_total_project_billing().click()
        self.logs.info("Total Project Button Clicked")

    def click_estimated_project_billing(self):
        self.wait_estimated_project_billing()
        self.get_estimated_project_billing().click()
        self.logs.info("Estimated Project Button Clicked")

class Order_Name(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Order Name' filter section
    select_order_name = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Order Name')]"  # Order Name section header
    select_type_order_name_button = "(//div[@class='ant-select-selector'])[1]"  # Type dropdown button
    select_type_order_name = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[1]" # Specific type option
    select_text_field_order_name = "(//input[@type='text'])[2]"  # Text field to input order name

    # Wait until 'Order Name' filter section is clickable
    def wait_order_name(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_order_name)

    # Wait until type dropdown is clickable
    def wait_type_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_order_name_button)

    # Wait until the specific type option is clickable
    def wait_type(self, type_order_name):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_order_name.format(type_order_name))

    # Wait until the text field is visible
    def wait_text_field(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_text_field_order_name)

    # Get the WebElement of the 'Order Name' section
    def get_order_name(self):
        return self.driver.find_element(By.XPATH, self.select_order_name)

    # Get the WebElement of the type dropdown button
    def get_type_button(self):
        return self.driver.find_element(By.XPATH, self.select_type_order_name_button)

    # Get all WebElements matching the specific type option
    def get_type(self, type_order_name):
        return self.driver.find_elements(By.XPATH, self.select_type_order_name.format(type_order_name))

    # Get the WebElement of the text input field
    def get_text_field(self):
        return self.driver.find_element(By.XPATH, self.select_text_field_order_name)

    # Click on the 'Order Name' section to expand it
    def click_order_name(self):
        self.wait_order_name()
        self.get_order_name().click()
        self.logs.info("Order Name Button Clicked")

    # Click the type dropdown to open the list of types
    def click_type_button(self):
        self.wait_type_button()
        self.get_type_button().click()
        self.logs.info("Order Type Button Clicked")

    # Click a specific type option from the dropdown
    def click_type(self, type_order_name):
        self.wait_type(type_order_name)
        for option in self.get_type(type_order_name):
            if option.text.strip() == type_order_name:
                option.click()
                break
        self.logs.info("Order Type Selected")

    # Enter the given text into the text field for filtering by order name
    def click_text_field(self, text_order_name):
        self.wait_text_field()
        self.get_text_field().send_keys(text_order_name)
        self.logs.info("Order Text Field Entered")

    # High-level method to perform the complete filter operation using Order Name
    def order_name(self, type_order_name, text):
        self.help.click_filter()  # Click the main filter button
        self.click_order_name()  # Expand the Order Name filter section
        self.click_type_button()  # Open the type dropdown
        self.click_type(type_order_name)  # Select the desired type
        self.click_text_field(text)  # Enter the order name in the text field
        self.logs.info("Filtered Order Name")  # Log completion

class Client_Name(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Order Name' filter section
    select_client_name = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Client Name')]"
    select_type_client_name_button = "(//div[@class='ant-select-selector'])[2]"
    select_type_client_name = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[2]"
    select_text_field_client_name = "(//input[@type='text'])[3]"

    # Wait until 'Client Name' filter section is clickable
    def wait_client_name(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_client_name)

    # Wait until type dropdown is clickable
    def wait_type_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_client_name_button)

    # Wait until the specific type option is clickable
    def wait_type(self, type_client_name):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_client_name.format(type_client_name))

    # Wait until the text field is visible
    def wait_text_field(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_text_field_client_name)

    # Get the WebElement of the 'Client Name' section
    def get_client_name(self):
        return self.driver.find_element(By.XPATH, self.select_client_name)

    # Get the WebElement of the type dropdown button
    def get_type_button(self):
        return self.driver.find_element(By.XPATH, self.select_type_client_name_button)

    # Get all WebElements matching the specific type option
    def get_type(self, type_client_name):
        return self.driver.find_elements(By.XPATH, self.select_type_client_name.format(type_client_name))

    # Get the WebElement of the text input field
    def get_text_field(self):
        return self.driver.find_element(By.XPATH, self.select_text_field_client_name)

    # Click on the 'Client Name' section to expand it
    def click_client_name(self):
        self.wait_client_name()
        self.get_client_name().click()
        self.logs.info("Client Name Button Clicked")

    # Click the type dropdown to open the list of types
    def click_type_button(self):
        self.wait_type_button()
        self.get_type_button().click()
        self.logs.info("Client Type Button Clicked")

    # Click a specific type option from the dropdown
    def click_type(self, type_client_name):
        self.wait_type(type_client_name)
        for option in self.get_type(type_client_name):
            if option.text.strip() == type_client_name:
                option.click()
                break
        self.logs.info("Client Type Selected")

    # Enter the given text into the text field for filtering by client name
    def click_text_field(self, text_client_name):
        self.wait_text_field()
        self.get_text_field().send_keys(text_client_name)
        self.logs.info("Client Text Field Entered")

    # High-level method to perform the complete filter operation using Client Name
    def client_name(self, type_client_name, text):
        self.help.click_filter()  # Click the main filter button
        self.click_client_name()  # Expand the Order Name filter section
        self.click_type_button()  # Open the type dropdown
        self.click_type(type_client_name)  # Select the desired type
        self.click_text_field(text)  # Enter the order name in the text field
        self.logs.info("Filtered Client Name")  # Log completion

class Project_Type(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Project Type' filter section
    select_project_type = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Project Type')]"
    select_types_project = "//span[@class='ant-checkbox-label'][normalize-space()='{}']"

    def wait_project_type(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_project_type)

    def wait_type(self, type_of_project):
        self.wait_for_clickability_of_element(By.XPATH, self.select_types_project.format(type_of_project))

    def get_project_type(self):
        return self.driver.find_element(By.XPATH, self.select_project_type)

    def get_type(self, type_of_project):
        return self.driver.find_elements(By.XPATH, self.select_types_project.format(type_of_project))

    def click_project_type(self):
        self.wait_project_type()
        self.get_project_type().click()
        self.logs.info("Project Type Button Clicked")

    def click_type(self, type_of_project):
        self.wait_type(type_of_project)
        for option in self.get_type(type_of_project):
            option.click()
        self.logs.info("Project Type Selected")

    def project_type(self, type_of_project):
        self.help.click_filter()
        self.click_project_type()
        self.click_type(type_of_project)
        self.logs.info("Project Type Button Clicked")

class Work_Type(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Work Type' filter section
    select_work_type = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Work Type')]"
    select_types_work = "//span[normalize-space()='{}']"

    def wait_work_type(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_work_type)

    def wait_type(self, type_of_work):
        self.wait_for_clickability_of_element(By.XPATH, self.select_types_work.format(type_of_work))

    def get_work_type(self):
        return self.driver.find_element(By.XPATH, self.select_work_type)

    def get_type(self, type_of_work):
        return self.driver.find_elements(By.XPATH, self.select_types_work.format(type_of_work))

    def click_work_type(self):
        self.wait_work_type()
        self.get_work_type().click()
        self.logs.info("Work Type Button Clicked")

    def click_type(self, type_of_work):
        self.wait_type(type_of_work)
        for option in self.get_type(type_of_work):
            option.click()
        self.logs.info("Work Type Selected")

    def work_type(self, type_of_work):
        self.help.click_filter()
        self.click_work_type()
        self.click_type(type_of_work)
        self.logs.info("Work Type Button Clicked")

class Account_Manager(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Account Manager' filter section
    select_account_manager = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Account Manager')]"
    select_account_manager_names = "//span[@class='ant-checkbox-label'][normalize-space()='{}']" #Format: nesar h

    def wait_account_manager(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_account_manager)

    def wait_type_account_manager(self, name_account_manager):
        self.wait_for_clickability_of_element(By.XPATH, self.select_account_manager_names.format(name_account_manager))

    def get_account_manager(self):
        return self.driver.find_element(By.XPATH, self.select_account_manager)

    def get_type_account_manager(self, name_account_manager):
        return self.driver.find_elements(By.XPATH, self.select_account_manager_names)

    def click_account_manager(self):
        self.wait_account_manager()
        self.get_account_manager().click()
        self.logs.info("Account Manager Button Clicked")

    def click_type_account_manager(self, name_account_manager):
        self.wait_type_account_manager(name_account_manager)
        for option in self.get_type_account_manager(name_account_manager):
            option.click()
        self.logs.info("Account Manager Selected")

    def account_manager(self, name_account_manager):
        self.click_account_manager()
        self.click_type_account_manager(name_account_manager)
        self.logs.info("Filtered Account Manager")

class Request_Type(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Account Manager' filter section
    select_request_type = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Request Type')]"
    select_type_request_button = "(//div[@class='ant-select-selector'])[3]"
    select_type_request = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[3]"
    select_text_field_request_type = "(//input[@type='text'])[4]"

    def wait_request_type(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_request_type)

    def wait_type_request_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_request_button)

    def wait_type_request(self, type_of_request):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_request_button.format(type_of_request))

    def wait_text_field_request_type(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_text_field_request_type)

    def get_request_type(self):
        return self.driver.find_element(By.XPATH, self.select_request_type)

    def get_type_request_button(self):
        return self.driver.find_element(By.XPATH, self.select_type_request_button)

    def get_type_request(self, type_of_request):
        return self.driver.find_element(By.XPATH, self.select_request_type.format(type_of_request))

    def get_text_field_request_type(self):
        return self.driver.find_element(By.XPATH, self.select_text_field_request_type)

    def click_request_type(self):
        self.wait_request_type()
        self.get_request_type().click()
        self.logs.info("Request Button Clicked")

    def click_type_request_button(self):
        self.wait_type_request_button()
        self.get_type_request_button().click()
        self.logs.info("Request Type Button Clicked")

    def click_type_request(self, type_of_request):
        self.wait_type_request(type_of_request)
        for option in self.get_type_request(type_of_request):
            if option.text.strip() == type_of_request:
                option.click()
                break
        self.logs.info("Request Type Selected")

    def click_text_field_request_type(self, text_field_request):
        self.wait_text_field_request_type()
        self.get_text_field_request_type().send_keys(text_field_request)
        self.logs.info("Request Text Field Entered")

    def request_type(self, type_of_request, text_field_request):
        self.help.click_filter()
        self.click_request_type()
        self.click_type_request_button()
        self.click_type_request(type_of_request)
        self.click_text_field_request_type(text_field_request)
        self.logs.info("Filtered Request Type")

class Order_Placed_At(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Order Placed At' filter section
    select_order_placed = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Order Placed At')]"

    def wait_order_placed(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_order_placed)

    def get_order_placed(self):
        return self.driver.find_element(By.XPATH, self.select_order_placed)

    def click_order_placed(self):
        self.wait_order_placed()
        self.get_order_placed().click()
        self.logs.info("Order Placed Button Clicked")

    



class Apply_Filter(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    filter_submit_button = "//button[@type='submit']"

    def wait_filter_submit_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.filter_submit_button)

    def get_filter_submit_button(self):
        return self.driver.find_element(By.XPATH, self.filter_submit_button)

    def click_filter_submit_button(self):
        self.wait_filter_submit_button()
        self.get_filter_submit_button().click()
        self.logs.info("Filtered Project Type")

class Logout(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class

    # XPath locators for various elements involved in the Logout operation
    profile_button = "//div[@class='ant-dropdown-trigger content']"  # Profile icon or menu
    logout_button = "//span[contains(text(),'Logout')]"  # Logout menu item

    # Wait until the profile button is clickable
    def wait_profile_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.profile_button)

    # Wait until the logout button is clickable
    def wait_logout_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.logout_button)

    # Get the profile button element after waiting for it to be clickable
    def get_profile_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.profile_button)

    # Get the logout button element after waiting for it to be clickable
    def get_logout_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.logout_button)

    # Click the profile button to reveal the logout option
    def click_profile_button(self):
        self.wait_profile_button()
        self.get_profile_button().click()
        self.logs.info("Profile Button Clicked")

    # Click the logout button to initiate logout
    def click_logout_button(self):
        self.wait_logout_button()
        self.get_logout_button().click()
        self.logs.info("Logout Button Clicked")

    # High-level method to perform the logout operation end-to-end
    def logout(self):
        self.click_profile_button()       # Step 1: Open the profile dropdown
        self.click_logout_button()        # Step 2: Click the logout option
        self.logs.info("User Logged Out Successfully")  # Log successful logout