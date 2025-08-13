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
    def click_organization_for_marketplace_view(self):
        """Wait until the marketplace organization dropdown is clickable."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_organization_for_marketplace_view)

    def click_organization(self, organization):
        """Wait until the specific organization option is clickable."""
        return self.wait_for_visibility_of_all_elements(By.XPATH, self.select_organization.format(organization))

    # Click Methods
    def organization_for_marketplace_view_click(self):
        """Click the marketplace organization dropdown."""
        self.click_organization_for_marketplace_view().click()
        self.logs.info("Select organization for marketplace view clicked")

    def organization_click(self, organization):
        """Click on the specified organization name from the dropdown list."""
        for org in self.click_organization(organization):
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
            self.organization_for_marketplace_view_click()
            self.organization_click(organization)
            self.logs.info(f"In {organization} marketplace view")
        except Exception as e:
            self.logs.error(f"Unable to click organization for: {e}")
            raise

class View(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    class View_Selection(baseclass):
        # Constructor to initialize the WebDriver instance
        def __init__(self, driver, logs):
            super().__init__(driver)
            self.driver = driver
            self.logs = logs
            self.actions = ActionChains(self.driver)

        select_view_button = "(//span[@class = 'ant-select-selection-item'])[2]"
        select_view = "//div[@class = 'ant-select-item-option-content']//span[contains(text(),'{}')]"

        def click_view_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.select_view_button)

        def click_view(self, view):
            return self.wait_for_visibility_of_all_elements(By.XPATH, self.select_view.format(view))

        def view_button_click(self):
            self.click_view_button().click()
            self.logs.info("View button clicked")

        def view_click(self, view):
            elements = self.click_view(view)
            for element in elements:
                if element.text == view:
                    element.click()
            self.logs.info("View clicked")

        def view_select(self, view):
            try:
                self.view_button_click()
                self.view_click(view)
                self.logs.info("View Selected")
            except Exception as e:
                self.logs.error(f"Unable to select view : {e}")
                raise

    class View_Creation(baseclass):
        # Constructor to initialize the WebDriver instance
        def __init__(self, driver, logs):
            super().__init__(driver)
            self.driver = driver
            self.logs = logs
            self.actions = ActionChains(self.driver)
            self.select_view = View.View_Selection(self.driver, self.logs)

        create_view_button = "//span[normalize-space()='Create New View']"
        name_field = "//input[@id='name']"
        checkboxes= "//span[normalize-space()= '{}']"
        ok_button = "//div[@class='ant-modal-footer']//div//div//button[@type='button']"
        create_new_button = "//span[normalize-space()='Create New']"
        update_existing_button = "//span[normalize-space()='Update Existing']"
        cancel_button = "//span[normalize-space()='Cancel']"

        def click_create_view_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.create_view_button)

        def input_name(self):
            return self.wait_for_visibility_of_element(By.XPATH, self.name_field)

        def select_checkbox(self, view_options):
            return self.wait_for_visibility_of_all_elements(By.XPATH, self.checkboxes.format(view_options))

        def click_ok_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.ok_button)

        def click_create_new_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.create_new_button)

        def click_cancel_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.cancel_button)

        def create_view_button_click(self):
            self.click_create_view_button().click()
            self.logs.info("View button clicked")

        def name_input(self, view_name):
            self.input_name().send_keys(view_name)
            self.logs.info("View name added successfully")

        def checkbox_select(self, view_options):
            WebDriverWait(self.driver, 30).until(EC.invisibility_of_element_located(By.XPATH, "//div[@class ='ant-modal-wrap']"))
            for option in self.select_checkbox(view_options):
                if option.text.strip() == view_options:
                    option.click()
            self.logs.info("Unchecked the unnecessary views and only necessary views are selected")

        def ok_button_click(self):
            self.click_ok_button().click()
            self.logs.info("Ok button clicked")

        def create_new_button_click(self):
            self.click_create_new_button().click()
            self.logs.info("Create new view button clicked")

        def create_new_view(self, view, view_name, view_options):
            try:
                self.select_view.view_select(view)
                time.sleep(5)
                self.create_view_button_click()
                self.name_input(view_name)
                self.checkbox_select(view_options)
                self.ok_button_click()
                self.create_new_button_click()
                self.logs.info("New view created successfully")
            except Exception as e:
                self.logs.error(f"Unable to create new view : {e}")
                raise

class Visible_Columns_Filter(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.actions = ActionChains(self.driver)

    cancel_button = "//span[normalize-space()='Visible Columns']"

    def click_cancel_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.cancel_button)

    def cancel_button_click(self):
        try:
            element = self.click_cancel_button()  # Get the element once
            self.actions.move_to_element(element).click(element).perform()
            self.logs.info("The visible columns are cleared")
        except Exception as e:
            self.logs.error(f"Unable to clear visible columns: {e}")
            raise

class Product_Table(baseclass):

    class Publish_To_Marketplace(baseclass):
        # Initializing the logger for this class with INFO level
        logs = utils.logger(loglevel=logging.INFO)

        # Constructor to initialize the WebDriver instance
        def __init__(self, driver):
            super().__init__(driver)
            self.driver = driver
            self.actions = ActionChains(self.driver)
            self.help = View.View_Selection(self.driver)


        select_cell_value = "//span[contains(normalize-space(.), '{}')]"
        checkboxes_list = "//div[contains(@class,'rg-cell rg-checkboxCell-cell')]"
        publish_to_marketplace_button = "//div[contains(@class,'rg-cell rg-checkboxCell-cell')]"
        marketplace_button = "//span[normalize-space()='{}']"
        market_place = "//div[@class='ant-modal-mask']"
        confirm_button = "//span[normalize-space()='Confirm']"
        proceed_confirmation_button = "//span[normalize-space()='YES']"

        def view_cell_value(self, id_variant):
            return self.wait_for_visibility_of_element(By.XPATH, self.select_cell_value.format(id_variant))

        def click_checkboxes_list(self):
            return self.wait_for_visibility_of_all_elements(By.XPATH, self.checkboxes_list)

        def click_publish_to_marketplace_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.publish_to_marketplace_button)

        def click_marketplace_button(self, marketplace):
            return self.wait_for_clickability_of_element(By.XPATH, self.marketplace_button.format(marketplace))

        def click_market_place(self):
            return self.wait_for_visibility_of_all_elements(By.XPATH, self.market_place)

        def click_confirm_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.confirm_button)

        def click_proceed_confirmation_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.proceed_confirmation_button)

        def checkbox_click(self, id_variant):
            for checkbox in self.click_checkboxes_list():
                if self.view_cell_value(id_variant).text.strip() == id_variant:
                    checkbox.click()
                    break
            self.logs.info("Checkbox is clicked")

        def publish_to_marketplace_button_click(self):
            self.click_publish_to_marketplace_button().click()
            self.logs.info("Publish to marketplace button is clicked")

        def marketplace_button_click(self, marketplace):
            try:
                for option in self.click_marketplace_button(marketplace):
                    if option.text.strip() == str(marketplace):
                        self.driver.execute_script("arguments[0].scrollIntoView(true);", option)
                        option.click()
                    self.logs.info(f"Marketplace '{marketplace}' selected")
            except Exception as e:
                self.logs.error(f"Could not select marketplace '{marketplace}': {e}")
                raise

        def confirm_button_click(self):
            self.click_confirm_button().click()
            self.logs.info("Confirm button is clicked")

        def proceed_confirmation_button_click(self):
            self.click_proceed_confirmation_button().click()
            self.logs.info("Proceed confirmation button is clicked")

        def publish_to_marketplace(self, view, variant, marketplace):
            time.sleep(2)
            self.help.view(view)
            self.checkbox_click(variant)
            self.publish_to_marketplace_button_click()
            self.marketplace_button_click(marketplace)
            self.confirm_button_click()
            self.proceed_confirmation_button_click()
            self.logs.info("Marketplace is selected")





