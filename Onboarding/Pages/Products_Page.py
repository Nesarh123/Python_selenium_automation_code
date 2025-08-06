# Importing necessary modules
import logging
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from Onboarding.Bases.Base_class import baseclass
from Onboarding.Utilities.Utils import utils
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.core import driver

class Organization(baseclass):
    # Initialize a logger specific to this class with INFO log level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: sets up the WebDriver instance and initializes ActionChains
    def __init__(self, driver):
        super().__init__(driver)  # Call the parent class constructor
        self.driver = driver      # Store the WebDriver instance
        self.actions = ActionChains(self.driver)  # For performing advanced user interactions

    # XPath locators
    # Locator for the organization selection dropdown in marketplace view
    select_organization_for_marketplace_view = "(//span[contains(@class,'ant-select-selection-item')])[1]"
    # Locator for selecting a specific organization by its displayed name
    select_organization = "//span[contains(@class, 'ant-typography')][normalize-space() = '{}']"

    # Wait Methods
    def wait_organization_for_marketplace_view(self):
        """Wait until the marketplace organization dropdown is clickable."""
        self.wait_for_clickability_of_element(By.XPATH, self.select_organization_for_marketplace_view)

    def wait_organization(self, organization):
        """Wait until the specific organization option is clickable."""
        self.wait_for_clickability_of_element(By.XPATH, self.select_organization.format(organization))

    # Getter Methods
    def get_organization_for_marketplace_view(self):
        """Get the marketplace organization dropdown WebElement."""
        return self.driver.find_element(By.XPATH, self.select_organization_for_marketplace_view)

    def get_organization(self, organization):
        """Get all WebElements matching the given organization name."""
        return self.driver.find_elements(By.XPATH, self.select_organization.format(organization))

    # Click Methods
    def click_organization_for_marketplace_view(self):
        """Click the marketplace organization dropdown."""
        self.wait_organization_for_marketplace_view()  # Ensure it's clickable
        self.get_organization_for_marketplace_view().click()
        self.logs.info("Select organization for marketplace view clicked")

    def click_organization(self, organization):
        """Click on the specified organization name from the dropdown list."""
        self.wait_organization(organization)  # Ensure the organization is clickable
        for org in self.get_organization(organization):
            if org.text == organization:  # Match exact text before clicking
                org.click()
        self.logs.info("Organization is selected")

    # High-Level Action Method
    def organization_for_marketplace_view(self, organization):
        """
        High-level method to switch to a specific organization in marketplace view.
        Combines dropdown click and organization selection.
        """
        try:
            self.click_organization_for_marketplace_view()
            self.click_organization(organization)
            self.logs.info("In the particular organization view")
        except Exception as e:
            self.logs.error(f"Unable to click organization for: {e}")
            raise

class View_Selection(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.actions = ActionChains(self.driver)

    select_view_button = "(//span[@class = 'ant-select-selection-item'])[2]"
    select_view = "//div[@class = 'ant-select-item-option-content']//span[contains(text(),'{}')]"

    def wait_view_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_view_button)

    def wait_view(self, view):
        self.wait_for_clickability_of_element(By.XPATH, self.select_view.format(view))

    def get_view_button(self):
        return self.driver.find_element(By.XPATH, self.select_view_button)

    def get_view(self, view):
        return self.driver.find_elements(By.XPATH, self.select_view.format(view))

    def click_view_button(self):
        self.wait_view_button()
        self.get_view_button().click()
        self.logs.info("View button clicked")


class Visible_Columns_Filter(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.actions = ActionChains(self.driver)

    cancel_button = "//span[normalize-space()='Visible Columns']"

    def wait_cancel_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.cancel_button)

    def get_cancel_button(self):
        return self.driver.find_element(By.XPATH, self.cancel_button)

    def click_cancel_button(self):
        self.wait_cancel_button()
        self.actions.move_to_element(self.get_cancel_button()).perform()
        self.wait_cancel_button()
        self.actions.click(self.get_cancel_button()).perform()

class Product_Table(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.actions = ActionChains(self.driver)
        self.help = Visible_Columns_Filter(self.driver)

    variant_id = "//div[@class='rg-pane rg-pane-center-middle']//span[normalize-space() = '{}']"
    checkboxes_list = "//div[contains(@class,'rg-cell rg-checkboxCell-cell')]"
    publish_to_marketplace_button = "//div[contains(@class,'rg-cell rg-checkboxCell-cell')]"
    marketplace_button = "//span[normalize-space()='{}']"
    market_place = "//div[@class='ant-modal-mask']"
    confirm_button = "//span[normalize-space()='Confirm']"
    proceed_confirmation_button = "//span[normalize-space()='YES']"

    def wait_variant_id(self, id_variant):
        self.wait_for_clickability_of_element(By.XPATH, self.variant_id.format(id_variant))

    def wait_checkboxes_list(self):
        self.wait_for_clickability_of_element(By.XPATH, self.checkboxes_list)

    def wait_publish_to_marketplace_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.publish_to_marketplace_button)

    def wait_marketplace_button(self, marketplace):
        self.wait_for_clickability_of_element(By.XPATH, self.marketplace_button.format(marketplace))

    def wait_market_place(self):
        self.wait_for_clickability_of_element(By.XPATH, self.market_place)

    def wait_confirm_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.confirm_button)

    def wait_proceed_confirmation_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.proceed_confirmation_button)

    def get_variant_id(self, id_variant):
        return self.driver.find_element(By.XPATH, self.variant_id.format(id_variant))

    def get_checkboxes_list(self):
        return self.driver.find_elements(By.XPATH, self.checkboxes_list)

    def get_publish_to_marketplace_button(self):
        return self.driver.find_element(By.XPATH, self.publish_to_marketplace_button)

    def get_marketplace_button(self, marketplace):
        return self.driver.find_element(By.XPATH, self.marketplace_button.format(marketplace))

    def get_market_place(self):
        return self.driver.find_element(By.XPATH, self.market_place)

    def get_confirm_button(self):
        return self.driver.find_element(By.XPATH, self.confirm_button)

    def get_proceed_confirmation_button(self):
        return self.driver.find_element(By.XPATH, self.proceed_confirmation_button)

    def click_checkbox(self, id_variant):
        self.wait_variant_id(id_variant)
        for checkbox in self.get_checkboxes_list():
            if self.get_variant_id(id_variant).text.strip() == str(id_variant):
                checkbox.click()
                break
        self.logs.info("Checkbox is clicked")

    def click_publish_to_marketplace_button(self):
        self.wait_publish_to_marketplace_button()
        self.get_publish_to_marketplace_button().click()
        self.logs.info("Publish to marketplace button is clicked")

    def click_marketplace_button(self, marketplace):
        try:
            self.wait_marketplace_button(marketplace)
            option = self.get_marketplace_button(marketplace)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", option)
            option.click()
            self.logs.info(f"Marketplace '{marketplace}' selected")
        except Exception as e:
            self.logs.error(f"Could not select marketplace '{marketplace}': {e}")
            raise

    def click_confirm_button(self):
        self.wait_confirm_button()
        self.get_confirm_button().click()
        self.logs.info("Confirm button is clicked")

    def click_proceed_confirmation_button(self):
        self.wait_proceed_confirmation_button()
        self.get_proceed_confirmation_button().click()
        self.logs.info("Proceed confirmation button is clicked")

    def publish_to_marketplace(self, variant, marketplace):
        self.help.click_cancel_button()
        self.click_checkbox(variant)
        self.click_publish_to_marketplace_button()
        self.click_marketplace_button(marketplace)
        self.click_confirm_button()
        self.click_proceed_confirmation_button()
        self.logs.info("Marketplace is selected")





