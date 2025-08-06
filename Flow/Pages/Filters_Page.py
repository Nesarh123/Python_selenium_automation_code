# Import required modules
import time
import logging
from datetime import date as dt_date
from selenium.webdriver.common.by import By
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils
from Flow.Pages.Home_Page import Filters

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
    select_type_order_name = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[1]"  # Specific type option
    select_text_field_order_name = "(//input[@type='text'])[2]"  # Text field to input order name

    # Wait until 'Order Name' filter section is clickable
    def click_order_name(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_order_name)

    # Wait until type dropdown is clickable
    def click_type_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_type_order_name_button)

    # Wait until the specific type option is clickable
    def click_type(self, type_order_name):
        return self.wait_for_visibility_of_all_elements(By.XPATH, self.select_type_order_name.format(type_order_name))

    # Wait until the text field is visible
    def input_text_field(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.select_text_field_order_name)

    # Click on the 'Order Name' section to expand it
    def order_name_click(self):
        self.click_order_name().click()
        self.logs.info("Order Name Button Clicked")

    # Click the type dropdown to open the list of types
    def type_button_click(self):
        self.click_type_button().click()
        self.logs.info("Order Type Button Clicked")

    # Click a specific type option from the dropdown
    def type_click(self, type_order_name):
        for option in self.click_type(type_order_name):
            if option.text.strip() == type_order_name:
                option.click()
                break
        self.logs.info("Order Type Selected")

    # Enter the given text into the text field for filtering by order name
    def text_field_click(self, text_order_name):
        self.input_text_field().send_keys(text_order_name)
        self.logs.info("Order Text Field Entered")

    # High-level method to perform the complete filter operation using Order Name
    def order_name(self, type_order_name, text_order_name):
        self.order_name_click()  # Expand the Order Name filter section
        self.type_button_click()  # Open the type dropdown
        self.type_click(type_order_name)  # Select the desired type
        self.text_field_click(text_order_name)  # Enter the order name in the text field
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
    def click_client_name(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_client_name)

    # Wait until type dropdown is clickable
    def click_type_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_type_client_name_button)

    # Wait until the specific type option is clickable
    def click_type(self, type_client_name):
        return self.wait_for_visibility_of_all_elements(By.XPATH, self.select_type_client_name.format(type_client_name))

    # Wait until the text field is visible
    def input_text_field(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.select_text_field_client_name)

    # Click on the 'Client Name' section to expand it
    def client_name_click(self):
        self.click_client_name().click()
        self.logs.info("Client Name Button Clicked")

    # Click the type dropdown to open the list of types
    def type_button_click(self):
        self.click_type_button().click()
        self.logs.info("Client Type Button Clicked")

    # Click a specific type option from the dropdown
    def type_click(self, type_client_name):
        for option in self.click_type(type_client_name):
            if option.text.strip() == type_client_name:
                option.click()
                break
        self.logs.info("Client Type Selected")

    # Enter the given text into the text field for filtering by client name
    def text_field_click(self, text_client_name):
        self.input_text_field().send_keys(text_client_name)
        self.logs.info("Client Text Field Entered")

    # High-level method to perform the complete filter operation using Client Name
    def client_name(self, type_client_name, text):
        self.client_name_click()  # Expand the Order Name filter section
        self.type_button_click()  # Open the type dropdown
        self.type_click(type_client_name)  # Select the desired type
        self.text_field_click(text)  # Enter the order name in the text field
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

    # Wait until 'Project Type' filter section is clickable
    def click_project_type_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_project_type)

    # Wait until specific project type options are visible
    def get_type_options(self, type_of_project):
        return self.wait_for_visibility_of_all_elements(
            By.XPATH, self.select_types_project.format(type_of_project)
        )

    # Click on the 'Project Type' section to expand it
    def project_type_click(self):
        self.click_project_type_button().click()
        self.logs.info("Project Type Button Clicked")

    # Click specific project type checkboxes
    def type_click(self, type_of_project):
        for project in type_of_project.split(","):
            project = project.strip()
            if project == "None" or not project:
                continue
            for option in self.get_type_options(project):
                option.click()
            self.logs.info(f"Work Type Selected: {project}")

    # High-level method to perform complete project type selection
    def project_type(self, type_of_project):
        self.project_type_click()
        time.sleep(1)
        self.type_click(type_of_project)
        self.logs.info("Project Type Filter Applied")

class Work_Type(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Work Type' filter section
    select_work_type = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Work Type')]"  # Work Type section header
    select_types_work = "//span[normalize-space()='{}']"  # Specific work type option

    # Wait until 'Work Type' filter section is clickable
    def click_work_type_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_work_type)

    # Wait until the specific work type options are visible
    def get_type_options(self, type_of_work):
        return self.wait_for_visibility_of_all_elements(By.XPATH, self.select_types_work.format(type_of_work))

    # Click on the 'Work Type' section to expand it
    def work_type_click(self):
        self.click_work_type_button().click()
        self.logs.info("Work Type Button Clicked")

    # Click specific work type(s)
    def type_click(self, type_of_work):
        for work in type_of_work.split(","):
            work = work.strip()
            if work == "None" or not work:
                continue
            for option in self.get_type_options(work):
                option.click()
            self.logs.info(f"Work Type Selected: {work}")

    # High-level method to perform the complete filter operation using Work Type
    def work_type(self, type_of_work):
        self.work_type_click()  # Expand the Work Type filter section
        self.type_click(type_of_work)  # Select the desired work type(s)
        self.logs.info("Work Type Filtered")  # Log completion

class Account_Manager(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Account Manager' filter section
    select_account_manager = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Account Manager')]"  # Account Manager section header
    select_account_manager_names = "//span[@class='ant-checkbox-label'][normalize-space()='{}']"  # Specific account manager option

    # Wait until 'Account Manager' filter section is clickable
    def click_account_manager_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_account_manager)

    # Wait until specific account manager options are clickable
    def get_account_manager_options(self, name_account_manager):
        return self.wait_for_visibility_of_all_elements(By.XPATH, self.select_account_manager_names.format(name_account_manager))

    # Click on the 'Account Manager' section to expand it
    def account_manager_click(self):
        self.click_account_manager_button().click()
        self.logs.info("Account Manager Button Clicked")

    # Click on all options that match the given account manager name(s)
    def type_click(self, name_account_manager):
        for account in name_account_manager.split(","):
            account = account.strip()
            if account == "None" or not account:
                continue
            for option in self.get_account_manager_options(account):
                option.click()
            self.logs.info(f"Account Manager Selected: {account}")

    # High-level method to perform the complete filter operation using Account Manager
    def account_manager(self, name_account_manager):
        self.account_manager_click()  # Expand the Account Manager filter section
        self.type_click(name_account_manager)  # Select the desired account manager(s)
        self.logs.info("Filtered Account Manager")  # Log completion

class Request_Type(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Request Type' filter section
    select_request_type = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Request Type')]"  # Request Type section header
    select_type_request_button = "(//div[@class='ant-select-selector'])[3]"  # Type dropdown button
    select_type_request = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[3]"  # Specific request type option
    select_text_field_request_type = "(//input[@type='text'])[4]"  # Input field for entering request type text

    # Wait until 'Request Type' filter section is clickable
    def click_request_type_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_request_type)

    # Wait until type dropdown is clickable
    def click_type_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_type_request_button)

    # Wait until the specific type option is clickable
    def click_type_option(self, type_of_request):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_type_request.format(type_of_request))

    # Wait until the text field is visible
    def input_text_field(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.select_text_field_request_type)

    # Click on the 'Request Type' section to expand it
    def request_type_click(self):
        self.click_request_type_button().click()
        self.logs.info("Request Type Button Clicked")

    # Click the dropdown to display available request types
    def type_button_click(self):
        self.click_type_button().click()
        self.logs.info("Request Type Dropdown Clicked")

    # Select the desired request type from the dropdown
    def type_click(self, type_of_request):
        for option in self.click_type_option(type_of_request):
            if option.text.strip() == type_of_request:
                option.click()
                break
        self.logs.info("Request Type Selected")

    # Enter the given value in the request type text field
    def text_field_click(self, text_field_request):
        self.input_text_field().send_keys(text_field_request)
        self.logs.info("Request Type Text Field Entered")

    # High-level method to perform the complete filter operation using Request Type
    def request_type(self, type_of_request, text_field_request):
        self.request_type_click()  # Expand the Request Type filter section
        self.type_button_click()  # Open the dropdown
        self.type_click(type_of_request)  # Select the desired type
        self.text_field_click(text_field_request)  # Enter request text
        self.logs.info("Filtered Request Type")  # Log completion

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
    start_date_button = "//input[@id='createdAt']"
    end_date_button = "(//input[@placeholder='End date'])[1]"
    all_date_button = "(//table[@class='ant-picker-content'])[1]//div[@class = 'ant-picker-cell-inner'][normalize-space() = '{}']"
    ok_button = "//span[normalize-space()='OK']"

    # Wait until 'Order Placed At' section is clickable
    def click_order_placed_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_order_placed)

    # Wait until start date input is clickable
    def click_start_date_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.start_date_button)

    # Wait until end date input is clickable
    def click_end_date_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.end_date_button)

    # Wait until a date in the calendar is clickable
    def click_date_option(self, date_order_placed_at):
        return self.wait_for_visibility_of_all_elements(By.XPATH, self.all_date_button.format(date_order_placed_at))

    # Wait until OK button is clickable
    def click_ok_button_element(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.ok_button)

    # Click 'Order Placed At' section
    def order_placed_click(self):
        self.click_order_placed_button().click()
        self.logs.info("Order Placed Button Clicked")

    # Click start date input
    def start_date_click(self):
        self.click_start_date_button().click()
        self.logs.info("Order Start Date Button Clicked")

    # Click end date input
    def end_date_click(self):
        self.click_end_date_button().click()
        self.logs.info("Order End Date Button Clicked")

    # Select a date from the calendar
    def date_click(self, date_order_placed_at):
        self.click_date_option(date_order_placed_at)
        time.sleep(2)  # Allow time for calendar to render

        # Determine the day to click
        if isinstance(date_order_placed_at, int):
            day = str(date_order_placed_at)
        elif isinstance(date_order_placed_at, dt_date):
            day = str(date_order_placed_at.day)
        else:
            raise ValueError("Expected a date object or integer for date_value")

        for date_elem in self.driver.find_elements(By.XPATH, self.all_date_button.format(date_order_placed_at)):
            if date_elem.text.strip() == day:
                date_elem.click()
                break
        self.logs.info("Order date selected")

    # Click OK button
    def ok_button_click(self):
        self.click_ok_button_element().click()
        self.logs.info("Order Ok Button Clicked")

    # High-level method to apply date filter
    def order_place_at(self, date_order_placed_at):
        self.order_placed_click()  # Expand section
        self.start_date_click()  # Open start date picker
        self.date_click(date_order_placed_at)  # Select date
        self.ok_button_click()  # Confirm start date
        self.end_date_click()  # Open end date picker
        self.date_click(date_order_placed_at)  # Select same end date
        self.ok_button_click()  # Confirm end date
        self.logs.info("Filtered Order Placed At")

class TAT(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call baseclass constructor for utility methods
        self.driver = driver      # Local driver reference
        self.help = Filters(driver)  # Reuse filter logic from Filters class

    # XPath locators for interacting with 'TAT' filter section
    select_tat = "//span[contains(text(),'TAT')]"
    select_start_date = "//input[@id='turnAroundTime']"
    select_end_date = "(//input[@placeholder='End date'])[2]"
    select_all_dates = "(//table[@class='ant-picker-content'])[2]//div[@class = 'ant-picker-cell-inner'][normalize-space() = '{}']"
    select_ok_button = "(//span[contains(text(),'OK')])[2]"

    # Wait until 'TAT' section is clickable
    def click_tat_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_tat)

    # Wait until Start Date input is clickable
    def click_start_date_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_start_date)

    # Wait until End Date input is clickable
    def click_end_date_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_end_date)

    # Wait until a date in the calendar is clickable
    def click_date_option(self, date_tat):
        return self.wait_for_visibility_of_all_elements(By.XPATH, self.select_all_dates.format(date_tat))

    # Wait until OK button is clickable
    def click_ok_button_element(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_ok_button)

    # Click 'TAT' section
    def tat_click(self):
        self.click_tat_button().click()
        self.logs.info("TAT Button Clicked")

    # Click Start Date input
    def start_date_click(self):
        self.click_start_date_button().click()
        self.logs.info("TAT Start Date Button Clicked")

    # Click End Date input
    def end_date_click(self):
        self.click_end_date_button().click()
        self.logs.info("TAT End Date Button Clicked")

    # Select date from calendar
    def date_click(self, date_tat):
        self.click_date_option(date_tat)
        time.sleep(2)  # Allow time for calendar to render

        # Determine the day value
        if isinstance(date_tat, dt_date):
            day = str(date_tat.day)
        elif isinstance(date_tat, int):
            day = str(date_tat)
        else:
            raise ValueError("Expected a date object or integer for date_value")

        for date_elem in self.driver.find_elements(By.XPATH, self.select_all_dates.format(date_tat)):
            if date_elem.text.strip() == day:
                date_elem.click()
                self.logs.info(f"TAT date selected: {day}")
                break
        else:
            self.logs.warning(f"TAT date '{day}' not found in calendar.")

    # Click OK button
    def ok_button_click(self):
        self.click_ok_button_element().click()
        self.logs.info("TAT Ok Button Clicked")

    # High-level method to apply TAT filter
    def tat(self, date_tat):
        self.tat_click()           # Expand section
        self.start_date_click()    # Open start date picker
        self.date_click(date_tat)  # Select start date
        self.ok_button_click()     # Confirm start date
        self.end_date_click()      # Open end date picker
        self.date_click(date_tat)  # Select end date
        self.ok_button_click()     # Confirm end date
        self.logs.info("Filtered TAT")

class Status(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call baseclass constructor for utility methods
        self.driver = driver      # Assign driver for local use
        self.help = Filters(driver)  # Create Filters instance to reuse filter logic

    # XPath locators for interacting with 'Status' filter section
    select_status = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Status')]"
    select_type_status = "//span[@class='ant-checkbox-label'][normalize-space()='{}']"

    # Wait until 'Status' section is clickable
    def click_status_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_status)

    # Wait until a specific Status option is clickable
    def click_status_type_option(self, status_type):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_type_status.format(status_type))

    # Click on the 'Status' section to expand it
    def status_click(self):
        self.click_status_button().click()
        self.logs.info("Status Button Clicked")

    # Click on one or more status type checkboxes
    def type_status_click(self, status_type):
        for stat in status_type.split(","):
            stat = stat.strip()
            if stat == "None" or not stat:
                continue
            self.click_status_type_option(stat)
            for option in self.driver.find_elements(By.XPATH, self.select_type_status.format(stat)):
                option.click()
            self.logs.info(f"Type of Status Selected: {stat}")

    # High-level method to perform complete status filter selection
    def status(self, status_type):
        self.status_click()         # Expand 'Status' filter section
        self.type_status_click(status_type)  # Select one or more status types
        self.logs.info("Filtered Status")

class Billing_Type(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver      # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Billing Type' filter section
    select_billing_type = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Billing Type')]"
    select_type_billing = "//span[normalize-space()='{}']"

    # Wait until 'Billing Type' filter section is clickable
    def click_billing_type_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_billing_type)

    # Wait until the specific billing type option is clickable
    def click_billing_type_option(self, billing_type):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_type_billing.format(billing_type))

    # Click on the 'Billing Type' section to expand it
    def billing_type_click(self):
        self.click_billing_type_button().click()
        self.logs.info("Billing Type Button Clicked")

    # Click one or more billing type options
    def type_billing_click(self, billing_type):
        for bill in billing_type.split(","):
            bill = bill.strip()
            if bill == "None" or not bill:
                continue
            self.click_billing_type_option(bill)
            for option in self.driver.find_elements(By.XPATH, self.select_type_billing.format(bill)):
                option.click()
            self.logs.info(f"Type Of Billing Selected: {bill}")

    # High-level method to perform the complete filter operation using Billing Type
    def billing_type(self, billing_type):
        self.billing_type_click()     # Expand the 'Billing Type' filter section
        self.type_billing_click(billing_type)  # Select one or more billing type options
        self.logs.info("Filtered Billing Type")

class Total_Project_Billing(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)       # Call to baseclass constructor for utility methods
        self.driver = driver           # Assign driver for local use in this class
        self.help = Filters(driver)    # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Total Project Billing' filter section
    select_total_project_billing = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Total Project Billing')]"
    select_type_total_project_button = "(//div[@class='ant-select-selector'])[4]"
    select_type_total_project = "(//div[@class = 'ant-select-item-option-content'][normalize-space()='{}'])[1]"
    select_text_field_total_project_billing = "(//input[@type='text'])[5]"

    # Wait until 'Total Project Billing' filter section is clickable
    def click_total_project_billing_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_total_project_billing)

    # Wait until the comparison type dropdown is clickable
    def click_type_total_project_button_element(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_type_total_project_button)

    # Wait until the specific comparison option is clickable
    def click_type_total_project_option(self, project_total_type):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_type_total_project.format(project_total_type))

    # Wait until the billing amount text field is visible
    def input_text_field_total_project_billing_element(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_text_field_total_project_billing)

    # Click on the 'Total Project Billing' section to expand it
    def total_project_billing_click(self):
        self.click_total_project_billing_button().click()
        self.logs.info("Total Project Billing Button Clicked")

    # Click the type dropdown to open the list of comparison types
    def type_total_project_button_click(self):
        self.click_type_total_project_button_element().click()
        self.logs.info("Type Of Total Project Button Clicked")

    # Select a specific comparison type from the dropdown
    def type_total_project_click(self, project_total_type):
        for option in self.driver.find_elements(By.XPATH, self.select_type_total_project.format(project_total_type)):
            if option.text.strip() == project_total_type:
                option.click()
                break
        self.logs.info("Total Project Type Clicked")

    # Enter the given amount in the text field
    def text_field_total_project_billing_click(self, text_field_total_project_billing):
        self.input_text_field_total_project_billing_element().send_keys(text_field_total_project_billing)
        self.logs.info("Entered Total Project Billing Values")

    # High-level method to perform the complete filter operation using Total Project Billing
    def total_project_billing(self, project_total_type, text_field_total_project_billing):
        self.total_project_billing_click()  # Expand the section
        self.type_total_project_button_click()  # Open the type dropdown
        self.type_total_project_click(project_total_type)  # Select comparison type
        self.text_field_total_project_billing_click(text_field_total_project_billing)  # Enter value
        self.logs.info("Filtered Total Project Billing")

class Estimated_Project_Billing(baseclass):
    # Logger instance initialized with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    def __init__(self, driver):
        super().__init__(driver)        # Initialize baseclass
        self.driver = driver            # Store driver instance
        self.help = Filters(driver)     # For shared filter actions

    # Locators
    select_estimated_project_billing = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Estimated Project Billing')]"
    select_type_estimated_project_button = "(//div[@class='ant-select-selector'])[5]"
    select_type_estimated_project = "(//div[@class = 'ant-select-item-option-content'][normalize-space()='{}'])[2]"
    select_text_field_estimated_project_billing = "(//input[@type='text'])[6]"

    # Actions
    def estimated_project_billing_click(self):
        """Expand the Estimated Project Billing section."""
        self.wait_for_clickability_of_element(By.XPATH, self.select_estimated_project_billing).click()
        self.logs.info("Estimated Project Billing Button Clicked")

    def type_estimated_project_button_click(self):
        """Click the dropdown to choose the type."""
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_estimated_project_button).click()
        self.logs.info("Type Of Estimated Project Button Clicked")

    def type_estimated_project_click(self, project_estimated_type):
        """Select a specific type from the dropdown."""
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_estimated_project.format(project_estimated_type))
        for option in self.driver.find_elements(By.XPATH, self.select_type_estimated_project.format(project_estimated_type)):
            if option.text.strip() == project_estimated_type:
                option.click()
                break
        self.logs.info("Estimated Project Type Clicked")

    def text_field_estimated_project_billing_input(self, text_field_estimated_project_billing):
        """Enter the estimated project billing value."""
        self.wait_for_clickability_of_element(By.XPATH, self.select_text_field_estimated_project_billing).send_keys(text_field_estimated_project_billing)
        self.logs.info("Entered Estimated Project Billing Values")

    # High-level flow
    def estimated_project_billing(self, project_estimated_type, text_field_estimated_project_billing):
        self.estimated_project_billing_click()
        self.type_estimated_project_button_click()
        self.type_estimated_project_click(project_estimated_type)
        self.text_field_estimated_project_billing_input(text_field_estimated_project_billing)
        self.logs.info("Filtered Estimated Project Billing")

class Cancel_Filter(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    select_cancel_button =  "//span[normalize-space()='playlist_remove']"

    def click_cancel(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_cancel_button)

    def cancel_click(self):
        self.click_cancel().click()
        self.logs.info("Cancel Filter Clicked")

class Apply_Filter(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse common filter functionality

    # XPath locator for the "Apply Filter" submit button
    filter_submit_button = "//button[@type='submit']"

    # Waits until the submit button becomes clickable
    def click_filter_submit_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.filter_submit_button)

    # Performs the click action on the filter's submit button
    def click_apply_filter_button(self):
        self.click_filter_submit_button().click()  # Clicks the button
        self.logs.info("Filtered Project Type")  # Logs the action

class Filters_Logic(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.filters = Filters(driver)
        self.on = Order_Name(driver)
        self.cn = Client_Name(driver)
        self.pt = Project_Type(driver)
        self.wt = Work_Type(driver)
        self.am = Account_Manager(driver)
        self.rt = Request_Type(driver)
        self.opt = Order_Placed_At(driver)
        self.tat = TAT(driver)
        self.stat = Status(driver)
        self.bt = Billing_Type(driver)
        self.tpb = Total_Project_Billing(driver)
        self.epb = Estimated_Project_Billing(driver)
        self.af = Apply_Filter(driver)

    def filters_logic(self, type_order_name, text_order_name, type_client_name, text_client_name,  type_of_project, type_of_work, name_account_manager,
                      type_of_request, text_field_request, date_order_placed_at, date_tat, status_type, billing_type, project_total_type,
                      text_field_total_project_billing, project_estimated_type, text_field_estimated_project_billing):

        self.filters.click_filter()

        if type_order_name or text_order_name:
            self.on.order_name(type_order_name, text_order_name)
        if type_client_name or text_client_name:
            self.cn.client_name(type_client_name, text_client_name)
        if type_of_project:
            self.pt.project_type(type_of_project)
        if type_of_work:
            self.wt.work_type(type_of_work)
        if name_account_manager:
            self.am.account_manager(name_account_manager)
        if type_of_request or text_field_request:
            self.rt.request_type(type_of_request, text_field_request)
        if date_order_placed_at:
            self.opt.order_place_at(date_order_placed_at)
        if date_tat:
            self.tat.tat(date_tat)
        if status_type:
            self.stat.status(status_type)
        if billing_type:
            self.bt.billing_type(billing_type)
        if project_total_type or text_field_total_project_billing:
            self.tpb.total_project_billing(project_total_type, text_field_total_project_billing)
        if project_estimated_type or text_field_estimated_project_billing:
            self.epb.estimated_project_billing(project_estimated_type, text_field_estimated_project_billing)
        self.af.click_apply_filter_button()