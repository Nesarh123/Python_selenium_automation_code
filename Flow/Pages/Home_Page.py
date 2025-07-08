# Import required modules
import logging
from selenium.webdriver import ActionChains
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
    add_order = "(//button)[2]"  # Assumes the second button on the page is 'Add Order'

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

    def wait_double_click(self):
        self.wait_for_clickability_of_element(By.XPATH, self.double_click)

    def get_double_click(self):
        return self.driver.find_element(By.XPATH, self.double_click)

    def double_clicked(self):
        """Double-click on the tab"""
        self.wait_double_click()
        dc = self.get_double_click()
        ActionChains(self.driver).double_click(dc).perform()
        self.logs.info("Clicked the tab")



