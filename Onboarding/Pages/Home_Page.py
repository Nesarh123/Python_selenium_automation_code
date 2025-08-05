# Importing necessary modules
import logging
from selenium.webdriver.common.by import By
from Onboarding.Bases.Base_class import baseclass
from Onboarding.Utilities.Utils import utils

# Onboard_Click class handles clicking the "Onboard" button
# Inherits from baseclass for reusable Selenium functions
class Onboard_Click(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # XPath for onboard button
    onboard_button = "//span[@class='group-label-text tour-step-onboard']"

    # Waits until the onboard button is clickable
    def wait_onboard_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.onboard_button)

    # Returns the onboard button web element
    def get_onboard_button(self):
        return self.driver.find_element(By.XPATH, self.onboard_button)

    # Performs the click action on the onboard button
    def click_onboard_button(self):
        self.wait_onboard_button()
        self.get_onboard_button().click()
        self.logs.info("Onboard Button Clicked")

# Product class handles interaction with the Products section
# Inherits from baseclass for reusable Selenium functions
class Product(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.help = Onboard_Click(self.driver)  # Utility class instance for clicking onboard button

    # XPath for the Products button
    product_button = "//span[normalize-space()='Products']"

    # Waits until the product button is clickable
    def wait_product_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.product_button)

    # Returns the product button web element
    def get_product_button(self):
        return self.driver.find_element(By.XPATH, self.product_button)

    # Clicks the product button
    def click_product_button(self):
        self.wait_product_button()
        self.get_product_button().click()
        self.logs.info("Product Button Clicked")

    # Executes the flow: Click onboard, then product
    def product(self):
        self.help.click_onboard_button()
        self.click_product_button()
        self.logs.info("Directed to Product Page")

# Taxonomies class handles interaction with the Taxonomies section
# Inherits from baseclass for reusable Selenium functions
class Taxonomies(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.help = Onboard_Click(self.driver)  # Utility class instance for clicking onboard button

    # XPath for the Taxonomies button
    taxonomies_button = "//span[normalize-space()='Taxonomies']"

    # Waits until the taxonomies button is clickable
    def wait_taxonomies_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.taxonomies_button)

    # Returns the taxonomies button web element
    def get_taxonomies_button(self):
        return self.driver.find_element(By.XPATH, self.taxonomies_button)

    # Clicks the taxonomies button
    def click_taxonomies_button(self):
        self.wait_taxonomies_button()
        self.get_taxonomies_button().click()
        self.logs.info("Taxonomies Button Clicked")

    # Executes the flow: Click onboard, then taxonomies
    def taxonomies(self):
        self.help.click_onboard_button()
        self.click_taxonomies_button()
        self.logs.info("Directed to taxonomies page")

# Dashboard class handles interaction with the Dashboard section
# Inherits from baseclass for reusable Selenium functions
class Dashboard(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.help = Onboard_Click(self.driver)  # Utility class instance for clicking onboard button

    # XPath for the Dashboard button
    dashboard_button = "//a[contains(@href,'/pim/dashboard')]//span[@class='sidebar-menu-label'][normalize-space()='Dashboard']"

    # Waits until the dashboard button is clickable
    def wait_dashboard_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.dashboard_button)

    # Returns the dashboard button web element
    def get_dashboard_button(self):
        return self.driver.find_element(By.XPATH, self.dashboard_button)

    # Clicks the dashboard button
    def click_dashboard(self):
        self.wait_dashboard_button()
        self.get_dashboard_button().click()
        self.logs.info("Dashboard Button Clicked")

    # Executes the flow: Click onboard, then dashboard
    def dashboard(self):
        self.help.click_onboard_button()
        self.click_dashboard()
        self.logs.info("Directed to dashboard page")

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