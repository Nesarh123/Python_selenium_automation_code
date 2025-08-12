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
    def click_onboard_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.onboard_button)

    # Performs the click action on the onboard button
    def onboard_button_click(self):
        self.click_onboard_button().click()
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
    def click_product_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.product_button)

    # Clicks the product button
    def product_button_click(self):
        self.click_product_button().click()
        self.logs.info("Product Button Clicked")

    # Executes the flow: Click onboard, then product
    def product(self):
        self.help.onboard_button_click()
        self.product_button_click()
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
    def click_taxonomies_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.taxonomies_button)

    # Clicks the taxonomies button
    def taxonomies_button_click(self):
        self.click_taxonomies_button().click()
        self.logs.info("Taxonomies Button Clicked")

    # Executes the flow: Click onboard, then taxonomies
    def taxonomies(self):
        self.help.onboard_button_click()
        self.taxonomies_button_click()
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
    def click_dashboard_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.dashboard_button)

    # Clicks the dashboard button
    def dashboard_click(self):
        self.click_dashboard_button().click()
        self.logs.info("Dashboard Button Clicked")

    # Executes the flow: Click onboard, then dashboard
    def dashboard(self):
        self.help.onboard_button_click()
        self.dashboard_click()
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
    def click_profile_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.profile_button)  # Added return so .click() works

    # Wait until the logout button is clickable
    def click_logout_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.logout_button)  # Added return so .click() works

    # Click the profile button to reveal the logout option
    def profile_button_click(self):
        self.click_profile_button().click()  # Now works because click_profile_button() returns an element
        self.logs.info("Profile Button Clicked")

    # Click the logout button to initiate logout
    def logout_button_click(self):
        self.click_logout_button().click()  # Now works because click_logout_button() returns an element
        self.logs.info("Logout Button Clicked")

    # High-level method to perform the logout operation end-to-end
    def logout(self):
        self.profile_button_click()       # Step 1: Open the profile dropdown
        self.logout_button_click()        # Step 2: Click the logout option
        self.logs.info("User Logged Out Successfully")  # Log successful logout