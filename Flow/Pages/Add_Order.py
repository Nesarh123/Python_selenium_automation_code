# Import necessary modules
import logging
import time

from selenium.common import NoSuchElementException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils


# Class for automating the "Add Order" functionality
# Inherits from baseclass (contains Selenium helper methods)
class Add_Order(baseclass):
    # Initialize logger with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    def __init__(self, driver):
        """
        Constructor for Add_Order class.
        :param driver: Selenium WebDriver instance
        """
        super().__init__(driver)
        self.driver = driver

    # Locators (XPaths) for all web elements on Add Order page
    select_dropdown_items = "//div[@class='ant-select-item-option-content']"
    select_project_type = "//input[@id='projectType']"
    select_catalog = "//div[@class='ant-select-item-option-content'][normalize-space()='{}']"
    select_work_type = "//input[@id='workType']"
    select_project = "//div[@class='ant-select-item-option-content'][normalize-space()='{}']"
    select_order_name = "//input[@id='name']"
    select_order_type = "//input[@id='orderType']"
    select_POC = "//div[@class='ant-select-item-option-content'][normalize-space()='{}']"
    select_account_manager = "//input[@id='assigneeId']"
    select_manager = "//span[@class='capitalize'][normalize-space()='{}']"
    select_client_name = "//input[@id='clientId']"
    select_demo = "//div[@name='{}']//div[@class='ant-select-item-option-content']"
    select_poc_name = "//input[@id='employeeId']"
    select_poc = "//div[@name='{}']//div[@class='ant-select-item-option-content']"
    select_client_work_type = "//div[@class='ant-select-selection-overflow']"
    select_client_catalog = "//div[@class='ant-select-item-option-content'][normalize-space()='{}']"
    select_tat = "//input[@id='turnAroundTime']"
    select_all_dates = "//td[@title]"
    select_ok = "//span[normalize-space()='OK']"
    select_cut_paste = "//span[@title='Enabled']"
    cut_paste_select = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[1]"
    select_AI_Editor = "(//span[@title='Disabled'])[1]"
    AI_Editor_select = "//div[contains(text(),'{}')]"
    select_enable_copyscape = "(//span[@title='Disabled'])[2]"
    enable_copyscape_select = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[3]"
    select_AI_Checker = "(//span[@title='Disabled'])[3]"
    AI_Checker_select = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[4]"
    select_sku = "//input[@id='skuCount']"
    select_description = "//textarea[@id='description']"
    select_next = "//button[@type='submit']"

    # Element interaction helpers
    # These methods wait for elements and return them for further actions

    def get_dropdown_items(self):
        """Wait for and return all dropdown items currently visible."""
        return self.wait_for_presence_of_all_elements(By.XPATH, self.select_dropdown_items)

    def click_project_type(self):
        """Wait for and return the project type dropdown input."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_project_type)

    def click_catalog(self, project_type):
        """Wait for and return the catalog option matching given project type."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_catalog.format(project_type))

    def click_work_type(self):
        """Wait for and return the work type dropdown input."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_work_type)

    def click_project(self, work_type):
        """Wait for and return the project option matching given work type."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_project.format(work_type))

    def input_order_name(self):
        """Wait for and return the order name input field."""
        return self.wait_for_visibility_of_element(By.XPATH, self.select_order_name)

    def click_order_type(self):
        """Wait for and return the order type dropdown."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_order_type)

    def click_POC(self, order_type):
        """Wait for and return POC dropdown for given order type."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_POC.format(order_type))

    def click_account_manager(self):
        """Wait for and return the account manager dropdown."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_account_manager)

    def click_manager(self, account_manager):
        """Wait for and return the manager option matching given account manager."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_manager.format(account_manager))

    def click_client_name(self):
        """Wait for and return the client name dropdown."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_client_name)

    def click_demo(self, client_name):
        """Wait for and return the demo option for given client name."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_demo.format(client_name))

    def click_poc_name(self):
        """Wait for and return the POC name dropdown."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_poc_name)

    def click_poc(self, poc_name):
        """Wait for and return the POC option for given POC name."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_poc.format(poc_name))

    def click_client_work_type(self):
        """Wait for and return the client work type dropdown."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_client_work_type)

    def click_client_catalog(self, client_work_type):
        """Wait for and return the client catalog option for given work type."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_client_catalog.format(client_work_type))

    def click_tat(self):
        """Wait for and return the TAT date picker."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_tat)

    def click_all_dates(self):
        """Wait for and return all available date elements."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_all_dates)

    def click_ok(self):
        """Wait for and return the OK button (date picker confirm)."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_ok)

    def click_cut_paste(self):
        """Wait for and return the cut-paste dropdown."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_cut_paste)

    def click_cut_paste_select(self, cut_paste_type):
        """Wait for and return the cut-paste option for given type."""
        return self.wait_for_clickability_of_element(By.XPATH, self.cut_paste_select.format(cut_paste_type))

    def click_ai_editor(self):
        """Wait for and return the AI editor dropdown."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_AI_Editor)

    def click_ai_editor_select(self, ai_editor_type):
        """Wait for and return AI editor option for given type."""
        return self.wait_for_clickability_of_element(By.XPATH, self.AI_Editor_select.format(ai_editor_type))

    def click_enable_copyscape(self):
        """Wait for and return the enable Copyscape dropdown."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_enable_copyscape)

    def click_enable_copyscape_select(self, copyscape_type):
        """Wait for and return the enable Copyscape option for given type."""
        return self.wait_for_clickability_of_element(By.XPATH, self.enable_copyscape_select.format(copyscape_type))

    def click_ai_checker(self):
        """Wait for and return the AI checker dropdown."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_AI_Checker)

    def click_ai_checker_select(self, ai_checker_type):
        """Wait for and return AI checker option for given type."""
        return self.wait_for_clickability_of_element(By.XPATH, self.AI_Checker_select.format(ai_checker_type))

    def input_sku(self):
        """Wait for and return SKU count input field."""
        return self.wait_for_visibility_of_element(By.XPATH, self.select_sku)

    def input_description(self):
        """Wait for and return description textarea."""
        return self.wait_for_visibility_of_element(By.XPATH, self.select_description)

    def click_next(self):
        """Wait for and return the Next button."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_next)

    # Dropdown selection utility
    def select_dropdown_item(self, option_text):
        """
        Selects a dropdown item by its visible text.
        :param option_text: Text to match in dropdown options
        :raises NoSuchElementException: If option not found
        """
        options = self.get_dropdown_items()
        for option in options:
            if option.text.strip() == option_text:
                option.click()
                return
        raise NoSuchElementException(f"Option '{option_text}' not found in dropdown.")

    # High-level action methods
    # These call click/input helpers, handle timing, and select values

    def project_type(self, project_type):
        """Selects the project type from the dropdown."""
        self.click_project_type().click()
        time.sleep(1)  # Allow dropdown to render
        self.select_dropdown_item(project_type)

    def work_type(self, work_type):
        """Selects the work type from the dropdown."""
        self.click_work_type().click()
        time.sleep(1)
        self.select_dropdown_item(work_type)

    def order_name(self, order_name):
        """Enters the order name into the input field."""
        self.input_order_name().send_keys(order_name)

    def order_type(self, order_type):
        """Selects the order type from the dropdown."""
        self.click_order_type().click()
        time.sleep(1)
        self.select_dropdown_item(order_type)

    def account_manager(self, account_manager):
        """Selects the account manager from the dropdown."""
        self.click_account_manager().click()
        time.sleep(1)
        self.select_dropdown_item(account_manager)

    def client_name(self, client_name):
        """Selects the client name from the dropdown."""
        self.click_client_name().click()
        time.sleep(1)
        self.select_dropdown_item(client_name)

    def poc_name(self, poc_name):
        """Selects the POC name from the dropdown."""
        self.click_poc_name().click()
        time.sleep(1)
        self.select_dropdown_item(poc_name)

    def client_work_type(self, client_work_type_list):
        """
        Selects one or multiple client work types from the dropdown.
        Accepts a string (single type) or a list of types.
        """
        self.click_client_work_type().click()
        time.sleep(1)
        if isinstance(client_work_type_list, str):
            client_work_type_list = [client_work_type_list]
        for item in client_work_type_list:
            self.select_dropdown_item(item)

    def tat(self, date):
        """
        Selects a Turn Around Time (TAT) date from the date picker.
        :param date: datetime.date object representing the target date.
        """
        self.click_tat().click()
        time.sleep(1)
        day = str(date.day)
        # Iterate through all date elements and select matching day
        for d in self.driver.find_elements(By.XPATH, self.select_all_dates):
            if d.text.strip() == day:
                d.click()
                break
        else:
            raise NoSuchElementException(f"TAT date '{date}' not found.")
        self.click_ok().click()

    def cut_paste(self, cut_paste_type):
        """Selects the cut-paste type from the dropdown."""
        self.click_cut_paste().click()
        time.sleep(1)
        self.select_dropdown_item(cut_paste_type)

    def ai_editor(self, ai_editor_select):
        """Selects the AI editor type from the dropdown."""
        self.click_ai_editor().click()
        time.sleep(1)
        self.select_dropdown_item(ai_editor_select)

    def enable_copyscape(self, copyscape_type):
        """Selects the Copyscape enable/disable option from the dropdown."""
        self.click_enable_copyscape().click()
        time.sleep(1)
        self.select_dropdown_item(copyscape_type)

    def ai_checker(self, ai_checker_type):
        """Selects the AI checker type from the dropdown."""
        self.click_ai_checker().click()
        time.sleep(1)
        self.select_dropdown_item(ai_checker_type)

    def no_of_sku(self, sku_number):
        """
        Clears any existing value and sets the SKU count.
        :param sku_number: Number of SKUs to be entered.
        """
        field = self.input_sku()
        field.send_keys(Keys.CONTROL + "a")  # Select all text
        field.send_keys(Keys.DELETE)         # Delete existing text
        field.send_keys(sku_number)          # Enter new value

    def description(self, description):
        """Enters text into the description field."""
        self.input_description().send_keys(description)

    def next(self):
        """Clicks the 'Next' button to proceed."""
        self.click_next().click()

    # Composite reusable steps
    def common_steps(self, order_name, order_type, account_manager,
                     client_name, poc_name, client_work_type, tat, description):
        """Performs common order creation steps."""
        self.order_name(order_name)
        self.order_type(order_type)
        self.account_manager(account_manager)
        self.client_name(client_name)
        self.poc_name(poc_name)
        self.client_work_type(client_work_type)
        self.tat(tat)
        self.description(description)

    # Full workflow for adding an order
    def add_order(self, project_type, work_type, order_name, order_type,
                  account_manager, client_name, poc_name, client_work_type, tat,
                  desc_text, ai_editor=None, cut_paste=None, enable_copyscape=None,
                  ai_checker=None, no_of_sku=None):
        """
        Automates the process of adding a new order.
        Handles different workflows for 'cataloging', 'content', and 'other task'.
        """
        self.project_type(project_type)
        order = project_type.strip().lower()

        if order == "cataloging":
            self.work_type(work_type)
            self.common_steps(order_name, order_type, account_manager, client_name,
                              poc_name, client_work_type, tat, desc_text)
            self.page_scroll()
            self.cut_paste(cut_paste)
            self.no_of_sku(no_of_sku)

        elif order == "content":
            self.work_type(work_type)
            self.common_steps(order_name, order_type, account_manager, client_name,
                              poc_name, client_work_type, tat, desc_text)
            self.ai_editor(ai_editor)
            self.page_scroll()
            self.cut_paste(cut_paste)
            self.enable_copyscape(enable_copyscape)
            self.ai_checker(ai_checker)

        elif order == "other task":
            self.common_steps(order_name, order_type, account_manager, client_name,
                              poc_name, client_work_type, tat, desc_text)
            self.no_of_sku(no_of_sku)

        self.next()