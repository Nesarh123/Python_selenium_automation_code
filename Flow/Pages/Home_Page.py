# Import required modules
import time

import logging
from selenium.common import TimeoutException
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils

class Order(baseclass):
    # Initialize logger with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: receives WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call baseclass constructor
        self.driver = driver      # Store driver locally

    # ----- LOCATOR -----
    # XPath for 'Add Order' button
    add_order = "//button[@type = 'button']//span[text() = 'Add Order']"

    # ----- WAIT METHOD -----
    def click_add_order(self):
        """
        Waits for 'Add Order' button to be clickable.
        Prevents errors from timing issues.
        """
        return self.wait_for_clickability_of_element(By.XPATH, self.add_order)

    # ----- ACTION METHOD -----
    def add_order_click(self):
        """
        Clicks on 'Add Order' button.
        Logs the action.
        """
        self.click_add_order().click()
        self.logs.info("Clicked on Add Order")

# Handles actions related to sending notifications
class Send(baseclass):
    # Initialize logger for tracking
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: sets up WebDriver and base methods
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # ----- LOCATOR -----
    # XPath for 'Send Notification' button
    send_button = "//span[@class='send-notification-btn']"

    # ----- WAIT METHOD -----
    def click_send_button(self):
        """
        Waits for 'Send' button to be clickable.
        Avoids issues from delays or animations.
        """
        return self.wait_for_clickability_of_element(By.XPATH, self.send_button)

    # ----- ACTION METHOD -----
    def send(self):
        """
        Clicks the 'Send' button and logs the action.
        """
        self.click_send_button().click()
        self.logs.info("Send Button Clicked")

class DoubleClick(baseclass):
    # Initialize logger for tracking
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: sets up WebDriver and base methods
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # XPath for dynamic tab name
    double_click = "//span[normalize-space()='{}']"

    def click_double_click(self, order_name):
        """
        Waits for the tab with given name to be clickable.
        """
        return self.wait_for_clickability_of_element(By.XPATH, self.double_click.format(order_name))

    def double_clicked(self, order_name):
        """
        Performs double-click on the given tab.
        Logs the action.
        """
        time.sleep(3)  # Temporary wait before interaction
        dc = self.click_double_click(order_name)
        ActionChains(self.driver).double_click(dc).perform()
        self.logs.info("Clicked the tab")

class Reusable_Methods(baseclass):
    # Initialize logger for tracking
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: sets up WebDriver and base methods
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # ----- LOCATORS -----
    # XPath for three-dot (options) button
    options_button = "(//span[normalize-space() = '{}']//following::span[normalize-space()='more_vert'])[1]"
    # XPath for success message after action
    success_message = "//div[@class = 'description-success']"

    # Wait for options button to be clickable
    def click_options_button(self, ordername):
        return self.wait_for_clickability_of_element(By.XPATH, self.options_button.format(ordername))

    # Wait for success message to appear
    def assert_success_message(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.success_message)

    # Click on options button for a specific order
    def options_button_click(self, ordername):
        self.click_options_button(ordername).click()
        self.logs.info("Successfully clicked options button")

    # Confirm success message is shown
    def success_message_assert(self):
        self.assert_success_message()

class Delete(baseclass):
    # Logger for tracking actions
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: sets up WebDriver and helper methods
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.helper = Reusable_Methods(driver)

    # ----- LOCATORS -----
    # XPath for 'Delete' and 'OK' buttons
    delete_button = "//span[normalize-space()='Delete']"
    ok_button = "//span[normalize-space()='OK']"

    # Wait for 'Delete' button to be clickable
    def click_delete_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.delete_button)

    # Wait for 'OK' button to be clickable
    def click_ok_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.ok_button)

    # Click the 'Delete' button
    def delete_button_click(self):
        self.click_delete_button().click()
        self.logs.info("Delete Button Clicked")

    # Click the 'OK' button to confirm
    def ok_button_click(self):
        self.click_ok_button().click()
        self.logs.info("OK Button Clicked")

    # Perform full delete flow for a specific order
    def delete_order(self, ordername):
        try:
            self.helper.click_options_button(ordername)  # Open menu
            self.delete_button_click()                  # Click 'Delete'
            self.ok_button_click()                      # Confirm delete
            self.helper.success_message_assert()        # Verify success message
            self.logs.info("Order is deleted")
        except TimeoutException:
            self.logs.error(f"Order name '{ordername}' not found on the page.")
            raise ValueError(f"Order name '{ordername}' not found on the page.")

class Hold(baseclass):
    # Logger for tracking actions
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: sets up WebDriver and helper methods
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.helper = Reusable_Methods(driver)

    # ----- LOCATORS -----
    hold_button = "//span[normalize-space()='Hold']"
    status_text = "//td[@class='ant-table-cell custom-order-header-cell'][normalize-space()='New Order']"
    ordername_text = "//span[normalize-space()='{}']"

    # Wait for Hold button to be clickable
    def click_hold_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.hold_button)

    # Wait for 'New Order' status text to be visible
    def view_status_text(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.status_text)

    # Wait for specific order name to be visible
    def view_ordername_text(self, ordername):
        return self.wait_for_visibility_of_element(By.XPATH, self.ordername_text.format(ordername))

    # Check if 'New Order' status is visible
    def status_new(self):
        self.view_status_text().is_displayed()

    # Get the text of the order name element
    def order_status(self, ordername):
        self.view_ordername_text(ordername).text.strip()

    # Click the Hold button
    def hold_button_click(self):
        self.click_hold_button().click()
        self.logs.info("Hold Button Clicked")

    # Perform the Hold action on a specific order
    def hold_order(self, ordername):
        try:
            # Optionally check status/ordername before proceeding
            self.helper.click_options_button(ordername)  # Open options
            self.hold_button_click()                     # Click Hold
            self.helper.success_message_assert()         # Check success
            self.logs.info("The order is on hold")
        except Exception:
            self.logs.error("There is an exception while holding the order")
            raise

class Resume_Order(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance and initializes helper classes
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.helper = Reusable_Methods(driver)  # For shared utility methods
        self.helper_hold = Hold(self.driver)    # For interacting with Hold button logic

    # ----- LOCATORS -----
    resume_button = "//span[normalize-space()='Resume']"
    status_text = "//td[@class = 'ant-table-cell custom-order-header-cell'][normalize-space() = 'New Order']"
    ordername_text = "//span[normalize-space()='Test_demo_cata']"

    # Wait until the Resume button is clickable
    def click_resume_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.resume_button)

    # Wait until 'New Order' status is visible
    def view_status_text(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.status_text)

    # Wait until the order name element is visible
    def view_ordername_text(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.ordername_text)

    # Check if the order has 'New Order' status
    def status_new(self):
        return self.view_status_text().is_displayed()

    # Get and return the visible order name from the UI
    def order_status(self):
        return self.view_ordername_text().text.strip()

    # Click the Resume button and log the action
    def resume_button_click(self):
        self.click_resume_button().click()
        self.logs.info("Resume Button Clicked")

    # Perform the resume operation on a specific order if status and name match
    def resume_order(self, ordername):
        try:
            if self.status_new() and self.order_status() == ordername:
                self.helper.click_options_button(ordername)      # Open options menu for the order
                self.helper_hold.click_hold_button()            # Temporarily put the order on hold
                self.helper.click_options_button(ordername)      # Re-open options to reveal Resume
                self.resume_button_click()                      # Click Resume to continue the order
        except Exception:
            self.logs.error("There is an exception while resuming the order")
            raise

class Filters(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Initialize baseclass utilities
        self.driver = driver      # Assign driver to the class

    # XPath locator for the 'Filter' button
    select_filter = "//span[normalize-space()='Filter']"

    # Wait until the Filter button is clickable
    def click_filter(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_filter)

    # Click the Filter button and log the action
    def filter(self):
        self.click_filter().click()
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
    def click_profile_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.profile_button)

    # Wait until the logout button is clickable
    def click_logout_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.logout_button)

    # Click the profile button to reveal the logout option
    def profile_button_click(self):
        self.click_profile_button().click()
        self.logs.info("Profile Button Clicked")

    # Click the logout button to initiate logout
    def logout_button_click(self):
        self.click_logout_button().click()
        self.logs.info("Logout Button Clicked")

    # High-level method to perform the logout operation end-to-end
    def logout(self):
        self.profile_button_click()       # Step 1: Open the profile dropdown
        self.logout_button_click()        # Step 2: Click the logout option
        self.logs.info("User Logged Out Successfully")  # Log successful logout