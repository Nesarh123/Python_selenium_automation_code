# Import required modules
import time

import logging
from selenium.common import TimeoutException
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

    double_click = "//span[normalize-space()='{}']"

    def wait_double_click(self, order_name):
        self.wait_for_clickability_of_element(By.XPATH, self.double_click.format(order_name))

    def get_double_click(self, order_name):
        return self.driver.find_element(By.XPATH, self.double_click.format(order_name))

    def double_clicked(self, order_name):
        """Double-click on the tab"""
        self.wait_double_click(order_name)
        time.sleep(3)
        dc = self.get_double_click(order_name)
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
    options_button = ".//span[contains(text(),'more_vert')]"  # XPath for locating all three-dot options buttons
    success_message = "//div[@class = 'description-success']"  # XPath to locate the success message after an action like delete


    # Wait until the options (three-dot) button is clickable
    def wait_options_button(self, ordername):
        self.wait_for_clickability_of_element(By.XPATH, self.options_button.format(ordername))

    # Wait until the success message is visible after deletion
    def wait_success_message(self):
        self.wait_for_visibility_of_element(By.XPATH, self.success_message)

    # Get all WebElements of the options buttons (for all orders)
    def get_options_button(self, ordername):
        return self.driver.find_element(By.XPATH, self.options_button.format(ordername))

    # Get the success message WebElement after deletion
    def get_success_message(self):
        return self.driver.find_element(By.XPATH, self.success_message)

    # Click the options button next to the specific order name
    def click_options_button(self, ordername):
        # Ensure options and the specific order are ready to interact with
        self.wait_options_button(ordername)
        self.get_options_button(ordername).click()
        self.logs.info("Successfully clicked options button")

    # Assert the success message is displayed to confirm the action completed
    def assert_success_message(self):
        self.wait_success_message()  # Wait for confirmation message
        self.get_success_message()  # Verify the message is visible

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
        try:
            self.helper.click_options_button(ordername)  # Open the options menu for the specific order
            self.click_delete_button()  # Click the Delete option from the dropdown
            self.click_ok_button()  # Confirm deletion in the popup
            self.helper.assert_success_message()  # Validate that a success message is shown
            self.logs.info("Order is deleted")  # Log the deletion action
        except TimeoutException:
            self.logs.error(f"Order name '{ordername}' not found on the page.")
            raise ValueError(f"Order name '{ordername}' not found on the page.")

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
    # status_text = "//td[@class = 'ant-table-cell custom-order-header-cell'][normalize-space() = 'New Order']"
    # ordername_text = "//span[normalize-space()='Test_demo_cata']"

    # Wait until the Hold button is clickable on the DOM
    def wait_hold_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.hold_button)

    # def wait_status_text(self):
    #     self.wait_for_visibility_of_element(By.XPATH, self.status_text)
    #
    # def wait_ordername_text(self):
    #     self.wait_for_visibility_of_element(By.XPATH, self.ordername_text)
    #
    # # Get the WebElement for the Hold button
    def get_hold_button(self):
        return self.driver.find_element(By.XPATH, self.hold_button)
    #
    # def get_status_text(self):
    #     return self.driver.find_element(By.XPATH, self.status_new)
    #
    # def get_ordername_text(self):
    #     return self.driver.find_element(By.XPATH, self.ordername_text)
    #
    # def status_new(self):
    #     self.wait_status_text()
    #     self.get_status_text().is_displayed()
    #
    # def order_status(self):
    #     self.wait_ordername_text()
    #     self.get_status_text().text.strip()

    # Wait and click the Hold button, log the action
    def click_hold_button(self):
        self.wait_hold_button()              # Ensure the button is ready to interact with
        self.get_hold_button().click()       # Click the Hold button
        self.logs.info("Hold Button Clicked")

    # High-level method to put a specific order on hold
    def hold_order(self, ordername):
        try:
            # if self.status_new() and self.ordername_text == ordername:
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
    status_text = "//td[@class = 'ant-table-cell custom-order-header-cell'][normalize-space() = 'New Order']"
    ordername_text = "//span[normalize-space()='Test_demo_cata']"

    # Wait until the Resume button is clickable
    def wait_resume_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.resume_button)

    def wait_status_text(self):
        self.wait_for_visibility_of_element(By.XPATH, self.status_new)

    def wait_ordername_text(self):
        self.wait_for_visibility_of_element(By.XPATH, self.ordername_text)

    # Get the WebElement of the Resume button
    def get_resume_button(self):
        return self.driver.find_element(By.XPATH, self.resume_button)

    def get_status_text(self):
        return self.driver.find_element(By.XPATH, self.status_new)

    def get_ordername_text(self):
        return self.driver.find_element(By.XPATH, self.ordername_text)

    def status_new(self):
        self.wait_status_text()
        self.get_status_text().is_displayed()

    def order_status(self):
        self.wait_ordername_text()
        self.get_status_text().text.strip()

    # Wait for and click the Resume button
    def click_resume_button(self):
        self.wait_resume_button()             # Wait until the Resume button is clickable
        self.get_resume_button().click()      # Click the Resume button
        self.logs.info("Resume Button Clicked")

    # High-level method to resume a specific order
    def resume_order(self, ordername):
        try:
            if self.status_new and self.ordername_text == ordername:
                self.helper.click_options_button(ordername)       # Open options for the specified order
                self.helper_hold.click_hold_button()              # Temporarily put the order on hold
                self.helper.click_options_button(ordername)       # Re-open options after holding the order
                self.click_resume_button()                        # Click Resume to continue the order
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
    select_filter = "//span[normalize-space()='Filter']"

    # Wait methods to ensure each element is clickable before interacting
    def wait_filter(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_filter)

    # Getter methods to locate the actual filter field WebElements
    def get_filter(self):
        return self.driver.find_element(By.XPATH, self.select_filter)

    # Click actions for each filter field
    def click_filter(self):
        self.wait_filter()
        self.get_filter().click()
        self.logs.info("Filter Button Clicked")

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