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
    particular_order = "//span[@class='capitalize'][normalize-space()='{}']"
    options_button = "(//span[@class='material-symbols-sharp options-icon'][normalize-space()='more_vert'])"
    success_message = "//div[@class = 'description-success']"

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
        self.wait_options_button()
        self.wait_particular_order(ordername)
        for option in self.get_options_button():
            if self.get_particular_order(ordername).is_displayed():
                option.click()
                break
        self.logs.info("Options Button Clicked")

    # Assert the success message for the options
    def assert_success_message(self):
        self.wait_success_message()  # Wait for confirmation message
        assert self.get_success_message().is_displayed()  # Verify success
        self.logs.info("Assertion is successful")


class Delete(baseclass):

    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.helper = Reusable_Methods(driver) # reuse logic from Reusable Methods Class

    # XPath locators for various elements involved in the delete operation
    delete_button = "//span[normalize-space()='Delete']"
    ok_button = "//span[normalize-space()='OK']"

    # Wait until the delete button is clickable
    def wait_delete_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.delete_button)

    # Wait until the OK button in the confirmation dialog is clickable
    def wait_ok_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.ok_button)

    # Click the delete button element
    def get_delete_button(self):
        return self.driver.find_element(By.XPATH, self.delete_button).click()

    # Click the OK button element in the confirmation dialog
    def get_ok_button(self):
        return self.driver.find_element(By.XPATH, self.ok_button).click()

    # Click the delete option from the dropdown
    def click_delete_button(self):
        self.wait_delete_button()
        self.get_delete_button()
        self.logs.info("Delete Button Clicked")

    # Confirm the delete action by clicking OK
    def click_ok_button(self):
        self.wait_ok_button()
        self.get_ok_button()
        self.logs.info("OK Button Clicked")

    # High-level method to perform the full delete order flow
    def delete_order(self, ordername):
        self.helper.click_options_button(ordername)  # Open options for specific order
        self.click_delete_button()            # Click Delete
        self.click_ok_button()                # Confirm deletion
        self.helper.assert_success_message() # Assert the success message
        self.logs.info("Order is deleted")    # Log deletion

class Hold(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.helper = Reusable_Methods(driver) # reuse logic from Reusable Methods Class

    hold_button = "//span[normalize-space()='Hold']"

    def wait_hold_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.hold_button)

    def get_hold_button(self):
        return self.driver.find_element(By.XPATH, self.hold_button)

    def click_hold_button(self):
        self.wait_hold_button()
        self.get_hold_button().click()
        self.logs.info("Hold Button Clicked")

    def hold_order(self, ordername):
        try:
            self.helper.click_options_button(ordername)  # Open options for specific order
            self.click_hold_button()
            self.helper.assert_success_message()
            self.logs.info("The order is on hold")
        except Exception:
            self.logs.error("There is an exception while holding the order")
            raise

class Resume_Order(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.helper = Reusable_Methods(driver) # reuse logic from Reusable Methods Class
        self.helper_hold = Hold(self.driver) #reuse logic from Hold Class


    resume_button = "//span[normalize-space()='Resume']"

    def wait_resume_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.resume_button)

    def get_resume_button(self):
        return self.driver.find_element(By.XPATH, self.resume_button)

    def click_resume_button(self):
        self.wait_resume_button()
        self.get_resume_button().click()
        self.logs.info("Resume Button Clicked")

    def resume_order(self, ordername):
        try:
            self.helper.click_options_button(ordername)
            self.helper_hold.click_hold_button()
            self.helper.click_options_button(ordername)
            self.click_resume_button()
            self.helper.assert_success_message()
        except Exception:
            self.logs.error("There is an exception while resuming the order")
            raise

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