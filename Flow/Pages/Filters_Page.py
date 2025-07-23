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
    def wait_order_name(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_order_name)

    # Wait until type dropdown is clickable
    def wait_type_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_order_name_button)

    # Wait until the specific type option is clickable
    def wait_type(self, type_order_name):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_order_name.format(type_order_name))

    # Wait until the text field is visible
    def wait_text_field(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_text_field_order_name)

    # Get the WebElement of the 'Order Name' section
    def get_order_name(self):
        return self.driver.find_element(By.XPATH, self.select_order_name)

    # Get the WebElement of the type dropdown button
    def get_type_button(self):
        return self.driver.find_element(By.XPATH, self.select_type_order_name_button)

    # Get all WebElements matching the specific type option
    def get_type(self, type_order_name):
        return self.driver.find_elements(By.XPATH, self.select_type_order_name.format(type_order_name))

    # Get the WebElement of the text input field
    def get_text_field(self):
        return self.driver.find_element(By.XPATH, self.select_text_field_order_name)

    # Click on the 'Order Name' section to expand it
    def click_order_name(self):
        self.wait_order_name()
        self.get_order_name().click()
        self.logs.info("Order Name Button Clicked")

    # Click the type dropdown to open the list of types
    def click_type_button(self):
        self.wait_type_button()
        self.get_type_button().click()
        self.logs.info("Order Type Button Clicked")

    # Click a specific type option from the dropdown
    def click_type(self, type_order_name):
        self.wait_type(type_order_name)
        for option in self.get_type(type_order_name):
            if option.text.strip() == type_order_name:
                option.click()
                break
        self.logs.info("Order Type Selected")

    # Enter the given text into the text field for filtering by order name
    def click_text_field(self, text_order_name):
        self.wait_text_field()
        self.get_text_field().send_keys(text_order_name)
        self.logs.info("Order Text Field Entered")

    # High-level method to perform the complete filter operation using Order Name
    def order_name(self, type_order_name, text_order_name):
        self.help.click_filter()  # Click the main filter button
        self.click_order_name()  # Expand the Order Name filter section
        self.click_type_button()  # Open the type dropdown
        self.click_type(type_order_name)  # Select the desired type
        self.click_text_field(text_order_name)  # Enter the order name in the text field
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
    def wait_client_name(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_client_name)

    # Wait until type dropdown is clickable
    def wait_type_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_client_name_button)

    # Wait until the specific type option is clickable
    def wait_type(self, type_client_name):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_client_name.format(type_client_name))

    # Wait until the text field is visible
    def wait_text_field(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_text_field_client_name)

    # Get the WebElement of the 'Client Name' section
    def get_client_name(self):
        return self.driver.find_element(By.XPATH, self.select_client_name)

    # Get the WebElement of the type dropdown button
    def get_type_button(self):
        return self.driver.find_element(By.XPATH, self.select_type_client_name_button)

    # Get all WebElements matching the specific type option
    def get_type(self, type_client_name):
        return self.driver.find_elements(By.XPATH, self.select_type_client_name.format(type_client_name))

    # Get the WebElement of the text input field
    def get_text_field(self):
        return self.driver.find_element(By.XPATH, self.select_text_field_client_name)

    # Click on the 'Client Name' section to expand it
    def click_client_name(self):
        self.wait_client_name()
        self.get_client_name().click()
        self.logs.info("Client Name Button Clicked")

    # Click the type dropdown to open the list of types
    def click_type_button(self):
        self.wait_type_button()
        self.get_type_button().click()
        self.logs.info("Client Type Button Clicked")

    # Click a specific type option from the dropdown
    def click_type(self, type_client_name):
        self.wait_type(type_client_name)
        for option in self.get_type(type_client_name):
            if option.text.strip() == type_client_name:
                option.click()
                break
        self.logs.info("Client Type Selected")

    # Enter the given text into the text field for filtering by client name
    def click_text_field(self, text_client_name):
        self.wait_text_field()
        self.get_text_field().send_keys(text_client_name)
        self.logs.info("Client Text Field Entered")

    # High-level method to perform the complete filter operation using Client Name
    def client_name(self, type_client_name, text):
        # self.help.click_filter()  # Click the main filter button
        self.click_client_name()  # Expand the Order Name filter section
        self.click_type_button()  # Open the type dropdown
        self.click_type(type_client_name)  # Select the desired type
        self.click_text_field(text)  # Enter the order name in the text field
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

    def wait_project_type(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_project_type)

    def wait_type(self, type_of_project):
        self.wait_for_clickability_of_element(By.XPATH, self.select_types_project.format(type_of_project))

    def get_project_type(self):
        return self.driver.find_element(By.XPATH, self.select_project_type)

    def get_type(self, type_of_project):
        return self.driver.find_elements(By.XPATH, self.select_types_project.format(type_of_project))

    def click_project_type(self):
        self.wait_project_type()
        self.get_project_type().click()
        self.logs.info("Project Type Button Clicked")

    def click_type(self, type_of_project):
        for project in type_of_project.split(","):
            project = project.strip()
            if project == "None" or not project:
                continue
            self.wait_type(project)
            for option in self.get_type(project):
                option.click()
            self.logs.info(f"Work Type Selected: {project}")

    def project_type(self, type_of_project):
        # self.help.click_filter()
        self.click_project_type()
        time.sleep(1)
        self.click_type(type_of_project)
        self.logs.info("Project Type Button Clicked")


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
    def wait_work_type(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_work_type)

    # Wait until the specific work type option is clickable
    def wait_type(self, type_of_work):
        self.wait_for_clickability_of_element(By.XPATH, self.select_types_work.format(type_of_work))

    # Get the WebElement of the 'Work Type' section
    def get_work_type(self):
        return self.driver.find_element(By.XPATH, self.select_work_type)

    # Get all WebElements matching the specific work type option
    def get_type(self, type_of_work):
        return self.driver.find_elements(By.XPATH, self.select_types_work.format(type_of_work))

    # Click on the 'Work Type' section to expand it
    def click_work_type(self):
        self.wait_work_type()
        self.get_work_type().click()
        self.logs.info("Work Type Button Clicked")

    # Click on all options that match the given work type(s)
    def click_type(self, type_of_work):
        for work in type_of_work.split(","):
            work = work.strip()
            if work == "None" or not work:
                continue
            self.wait_type(work)
            for option in self.get_type(work):
                option.click()
            self.logs.info(f"Work Type Selected: {work}")

    # High-level method to perform the complete filter operation using Work Type
    def work_type(self, type_of_work):
        # self.help.click_filter()  # Click the main filter button
        self.click_work_type()  # Expand the Work Type filter section
        self.click_type(type_of_work)  # Select the desired work type(s)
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
    def wait_account_manager(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_account_manager)

    # Wait until a specific account manager checkbox option is clickable
    def wait_type_account_manager(self, name_account_manager):
        self.wait_for_clickability_of_element(By.XPATH, self.select_account_manager_names.format(name_account_manager))

    # Get the WebElement of the 'Account Manager' section
    def get_account_manager(self):
        return self.driver.find_element(By.XPATH, self.select_account_manager)

    # Get all WebElements matching the specific account manager option
    def get_type_account_manager(self, name_account_manager):
        return self.driver.find_elements(By.XPATH, self.select_account_manager_names)

    # Click on the 'Account Manager' section to expand it
    def click_account_manager(self):
        self.wait_account_manager()
        self.get_account_manager().click()
        self.logs.info("Account Manager Button Clicked")

    # Click on all options that match the given account manager name(s)
    def click_type_account_manager(self, name_account_manager):
        for account in name_account_manager.split(","):
            account = account.strip()
            if account == "None" or not account:
                continue
            self.wait_type_account_manager(account)
            for option in self.get_type_account_manager(account):
                option.click()
            self.logs.info(f"Work Type Selected: {account}")

    # High-level method to perform the complete filter operation using Account Manager
    def account_manager(self, name_account_manager):
        # self.help.click_filter() # Click the main filter button
        self.click_account_manager()  # Expand the Account Manager filter section
        self.click_type_account_manager(name_account_manager)  # Select the desired account manager(s)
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

    # Wait until the 'Request Type' filter section is clickable
    def wait_request_type(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_request_type)

    # Wait until the type dropdown button is clickable
    def wait_type_request_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_request_button)

    # Wait until the specific type option is clickable
    def wait_type_request(self, type_of_request):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_request.format(type_of_request))

    # Wait until the text input field is visible
    def wait_text_field_request_type(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_text_field_request_type)

    # Get the WebElement of the 'Request Type' section
    def get_request_type(self):
        return self.driver.find_element(By.XPATH, self.select_request_type)

    # Get the WebElement of the dropdown button for type selection
    def get_type_request_button(self):
        return self.driver.find_element(By.XPATH, self.select_type_request_button)

    # Get all WebElements matching the specific request type option
    def get_type_request(self, type_of_request):
        return self.driver.find_elements(By.XPATH, self.select_type_request.format(type_of_request))

    # Get the WebElement of the text input field
    def get_text_field_request_type(self):
        return self.driver.find_element(By.XPATH, self.select_text_field_request_type)

    # Click on the 'Request Type' section to expand it
    def click_request_type(self):
        self.wait_request_type()
        self.get_request_type().click()
        self.logs.info("Request Button Clicked")

    # Click the dropdown to display available request types
    def click_type_request_button(self):
        self.wait_type_request_button()
        self.get_type_request_button().click()
        self.logs.info("Request Type Button Clicked")

    # Select the desired request type from the dropdown
    def click_type_request(self, type_of_request):
        self.wait_type_request(type_of_request)
        for option in self.get_type_request(type_of_request):
            if option.text.strip() == type_of_request:
                option.click()
                break
        self.logs.info("Request Type Selected")

    # Enter the given value in the request type text field
    def click_text_field_request_type(self, text_field_request):
        self.wait_text_field_request_type()
        self.get_text_field_request_type().send_keys(text_field_request)
        self.logs.info("Request Text Field Entered")

    # High-level method to perform the complete filter operation using Request Type
    def request_type(self, type_of_request, text_field_request):
        # self.help.click_filter()  # Click the main filter button
        self.click_request_type()  # Expand the Request Type filter section
        self.click_type_request_button()  # Open the dropdown
        self.click_type_request(type_of_request)  # Select the desired type
        self.click_text_field_request_type(text_field_request)  # Enter request text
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
    select_order_placed = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Order Placed At')]"  # Section header
    start_date_button = "//input[@id='createdAt']"  # Start date calendar input
    end_date_button = "(//input[@placeholder='End date'])[1]"  # End date calendar input
    all_date_button = "(//table[@class='ant-picker-content'])[1]//div[@class = 'ant-picker-cell-inner'][normalize-space() = '{}']"  # All date options in calendar
    ok_button = "//span[normalize-space()='OK']"  # OK button to confirm date selection

    # Wait until 'Order Placed At' section is clickable
    def wait_order_placed(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_order_placed)

    # Wait until start date input is clickable
    def wait_start_date(self):
        self.wait_for_clickability_of_element(By.XPATH, self.start_date_button)

    # Wait until end date input is clickable
    def wait_end_date(self):
        self.wait_for_clickability_of_element(By.XPATH, self.end_date_button)

    # Wait until date elements are clickable in calendar popup
    def wait_all_date_button(self, date_order_placed_at):
        self.wait_for_clickability_of_element(By.XPATH, self.all_date_button.format(date_order_placed_at))

    # Wait until OK button is clickable in date picker
    def wait_ok_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.ok_button)

    # Get the WebElement for the 'Order Placed At' section
    def get_order_placed(self):
        return self.driver.find_element(By.XPATH, self.select_order_placed)

    # Get the WebElement for the start date input
    def get_start_date(self):
        return self.driver.find_element(By.XPATH, self.start_date_button)

    # Get the WebElement for the end date input
    def get_end_date(self):
        return self.driver.find_element(By.XPATH, self.end_date_button)

    # Get all date WebElements available in the calendar
    def get_all_date_button(self, date_order_placed_at):
        return self.driver.find_elements(By.XPATH, self.all_date_button.format(date_order_placed_at))

    # Get the WebElement for the OK button in the calendar popup
    def get_ok_button(self):
        return self.driver.find_element(By.XPATH, self.ok_button)

    # Click on the 'Order Placed At' section to expand it
    def click_order_placed(self):
        self.wait_order_placed()
        self.get_order_placed().click()
        self.logs.info("Order Placed Button Clicked")

    # Click the start date field to open the calendar
    def click_start_date(self):
        self.wait_start_date()
        self.get_start_date().click()
        self.logs.info("Order Start Date Button Clicked")

    # Click the end date field to open the calendar
    def click_end_date(self):
        self.wait_end_date()
        self.get_end_date().click()
        self.logs.info("Order End Date Button Clicked")

    # Select a specific day from the calendar based on given `date` object
    def click_all_dates(self, date_order_placed_at):
        self.wait_all_date_button(date_order_placed_at)
        time.sleep(2)  # Allow time for calendar to render
        #Determine the day as string based on input type
        if isinstance(date_order_placed_at, int):
            day = str(date_order_placed_at)
        elif isinstance(date_order_placed_at, dt_date):
            day = str(date_order_placed_at.day)
        else:
            raise ValueError("Expected a date object or integer for date_value")
        # Select the date from the calendar popup
        for date_elem in self.get_all_date_button(date_order_placed_at):
            if date_elem.text.strip() == day:
                date_elem.click()
                return
        self.logs.info("Order date selected")

    # Click the OK button to confirm the selected date
    def click_ok_button(self):
        self.wait_ok_button()
        self.get_ok_button().click()
        self.logs.info("Order Ok Button Clicked")

    # High-level method to apply the date filter using the same start and end date
    def order_place_at(self, date_order_placed_at):
        self.help.click_filter()  # Click the main filter button
        self.click_order_placed()  # Expand the 'Order Placed At' section
        self.click_start_date()  # Open start date picker
        self.click_all_dates(date_order_placed_at)  # Select the desired start date
        self.click_ok_button()  # Confirm start date
        self.click_end_date()  # Open end date picker
        self.click_all_dates(date_order_placed_at)  # Select the same end date (for single-day filter)
        self.click_ok_button()  # Confirm end date
        self.logs.info("Filtered Order Placed At")  # Log completion

class TAT(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'TAT' filter section
    select_tat = "//span[contains(text(),'TAT')]"
    select_start_date = "//input[@id='turnAroundTime']"
    select_end_date = "(//input[@placeholder='End date'])[2]"
    select_all_dates = "(//table[@class='ant-picker-content'])[2]//div[@class = 'ant-picker-cell-inner'][normalize-space() = '{}']"
    select_ok_button = "(//span[contains(text(),'OK')])[2]"

    # Waits until the TAT filter is clickable
    def wait_tat(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_tat)

    # Waits until the Start Date calendar input is clickable
    def wait_start_date(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_start_date)

    # Waits until the End Date calendar input is clickable
    def wait_end_date(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_end_date)

    # Waits until the calendar date buttons are clickable
    def wait_all_dates_button(self, date_tat):
        self.wait_for_clickability_of_element(By.XPATH, self.select_all_dates.format(date_tat))

    # Waits until the OK button is clickable
    def wait_ok_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_ok_button)

    # Returns the 'TAT' filter clickable element
    def get_tat(self):
        return self.driver.find_element(By.XPATH, self.select_tat)

    # Returns the Start Date input element
    def get_start_date(self):
        return self.driver.find_element(By.XPATH, self.select_start_date)

    # Returns the End Date input element
    def get_end_date(self):
        return self.driver.find_element(By.XPATH, self.select_end_date)

    # Returns all available date buttons (calendar cells)
    def get_all_dates_button(self, date_tat):
        return self.driver.find_elements(By.XPATH, self.select_all_dates.format(date_tat))

    # Returns the OK button element
    def get_ok_button(self):
        return self.driver.find_element(By.XPATH, self.select_ok_button)

    # Clicks on the 'TAT' section to expand the filter panel
    def click_tat(self):
        self.wait_tat()
        self.get_tat().click()
        self.logs.info("Tat Button Clicked")

    # Clicks the calendar Start Date field
    def click_start_date(self):
        self.wait_start_date()
        self.get_start_date().click()
        self.logs.info("TAT Start Date Button Clicked")

    # Clicks the calendar End Date field
    def click_end_date(self):
        self.wait_end_date()
        self.get_end_date().click()
        self.logs.info("TAT End Date Button Clicked")

    # Selects the specified day from the calendar
    def click_all_dates(self, date_tat):
        """
        Selects a date from the calendar popup by matching the day.
        Accepts a datetime.date object or an integer day.
        """
        self.wait_all_dates_button(date_tat)  # Wait for calendar to be ready
        time.sleep(2)  # Ensure calendar UI is fully rendered

        # Extract day as string (e.g., "5", "22") based on input type
        if isinstance(date_tat, dt_date):
            target_day = str(date_tat.day)
        elif isinstance(date_tat, int):
            target_day = str(date_tat)
        else:
            raise ValueError("click_all_dates() expects a datetime.date or integer.")

        # Click on the matching day in calendar
        for calendar_cell in self.get_all_dates_button(date_tat):
            if calendar_cell.text.strip() == target_day:
                calendar_cell.click()
                self.logs.info(f"TAT date selected: {target_day}")
                return

        self.logs.warning(f"TAT date '{target_day}' not found in calendar.")

    # Clicks the OK button after date selection
    def click_ok_button(self):
        self.wait_ok_button()
        self.get_ok_button().click()
        self.logs.info("TAT Ok Button Clicked")

    # High-level method to apply the 'TAT' filter using the same date for start and end
    def tat(self, date_tat):
        # self.help.click_filter()              # Expands the main filter panel
        self.click_tat()                      # Expands the TAT section
        self.click_start_date()              # Clicks the start date input
        self.click_all_dates(date_tat)           # Selects the start date
        self.click_ok_button()               # Confirms the date
        self.click_end_date()                # Clicks the end date input
        self.click_all_dates(date_tat)           # Selects the end date
        self.click_ok_button()               # Confirms the date
        self.logs.info("Filtered TAT")       # Logs successful filter application

class Status(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Status' filter section
    select_status = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Status')]"
    select_type_status = "//span[@class='ant-checkbox-label'][normalize-space()='{}']"

    # Waits until the Status section is clickable
    def wait_status(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_status)

    # Waits until a specific Status type checkbox is clickable
    def wait_type_status(self, status_type):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_status.format(status_type))

    # Returns the Status section element
    def get_status(self):
        return self.driver.find_element(By.XPATH, self.select_status)

    # Returns the checkbox element corresponding to the given status type
    def get_type_status(self, status_type):
        return self.driver.find_elements(By.XPATH, self.select_type_status.format(status_type))

    # Expands the Status filter section
    def click_status(self):
        self.wait_status()
        self.get_status().click()
        self.logs.info("Status Button Clicked")

    # Selects the given status type checkbox from the list
    def click_type_status(self, status_type):
        for stat in status_type.split(","):
            stat = stat.strip()
            if stat == "None" or not stat:
                continue
            self.wait_type_status(status_type)
            for status_option in self.get_type_status(status_type):  # Bug: get_type_status returns a single element, not iterable
                status_option.click()
            self.logs.info(f"Type of Status Selected: {stat}")

    # High-level method to apply the Status filter
    def status(self, status_type):
        # self.help.click_filter()              # Opens the main filter section
        self.click_status()                   # Expands the Status dropdown
        self.click_type_status(status_type)   # Selects the specific status type
        self.logs.info("Filtered Status")     # Logs that status filtering is complete

class Billing_Type(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Billing Type' filter section
    select_billing_type = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Billing Type')]"
    select_type_billing = "//span[normalize-space()='{}']"

    # Waits until the 'Billing Type' dropdown is clickable
    def wait_billing_type(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_billing_type)

    # Waits until a specific billing type option is clickable
    def wait_type_billing(self, billing_type):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_billing.format(billing_type))

    # Returns the element for 'Billing Type' section
    def get_billing_type(self):
        return self.driver.find_element(By.XPATH, self.select_billing_type)

    # Returns the billing type checkbox element for the given billing type
    def get_type_billing(self, billing_type):
        return self.driver.find_elements(By.XPATH, self.select_type_billing.format(billing_type))

    # Expands the 'Billing Type' section in the filter
    def click_billing_type(self):
        self.wait_billing_type()
        self.get_billing_type().click()
        self.logs.info("Billing Type Button Clicked")

    # Selects the specified billing type option from the list
    def click_type_billing(self, billing_type):
        for bill in billing_type.split(","):
            bill = bill.strip()
            if bill == "None" or not bill:
                continue
            self.wait_type_billing(bill)
            for billing_option in self.get_type_billing(bill):
                billing_option.click()
            self.logs.info("Type Of Billing Selected")

    # High-level method to apply the 'Billing Type' filter
    def billing_type(self, billing_type):
        # self.help.click_filter()                    # Opens the filter panel
        self.click_billing_type()                   # Expands the Billing Type dropdown
        self.click_type_billing(billing_type)       # Selects the specific billing type
        self.logs.info("Filtered Billing Type")     # Logs that billing type filter is applied

class Total_Project_Billing(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Total Project Billing' filter section
    select_total_project_billing = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Total Project Billing')]"
    select_type_total_project_button = "(//div[@class='ant-select-selector'])[4]"  # Dropdown to choose type (e.g., =, >, <)
    select_type_total_project = "(//div[@class = 'ant-select-item-option-content'][normalize-space()='{}'])[1]"  # Dropdown option
    select_text_field_total_project_billing = "(//input[@type='text'])[5]"  # Input field for the billing amount

    # Wait until the 'Total Project Billing' section is clickable
    def wait_total_project_billing(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_total_project_billing)

    # Wait until the comparison type dropdown button is clickable
    def wait_type_total_project_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_total_project_button)

    # Wait until the specific comparison option (e.g., "Equals", "Greater Than") is clickable
    def wait_type_total_project(self, project_total_type):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_total_project.format(project_total_type))

    # Wait until the text input field for billing amount is clickable
    def wait_text_field_total_project_billing(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_text_field_total_project_billing)

    # Get the element for 'Total Project Billing' filter header
    def get_total_project_billing(self):
        return self.driver.find_element(By.XPATH, self.select_total_project_billing)

    # Get the dropdown trigger element to choose the comparison type
    def get_type_total_project_button(self):
        return self.driver.find_element(By.XPATH, self.select_type_total_project_button)

    # Get all matching dropdown options (only one should match logically)
    def get_type_total_project(self, project_total_type):
        return self.driver.find_elements(By.XPATH, self.select_type_total_project.format(project_total_type))

    # Get the input field to enter the billing value
    def get_text_field_total_project_billing(self):
        return self.driver.find_element(By.XPATH, self.select_text_field_total_project_billing)

    # Clicks the 'Total Project Billing' filter header to expand the section
    def click_total_project_billing(self):
        self.wait_total_project_billing()
        self.get_total_project_billing().click()
        self.logs.info("Total Project Button Clicked")

    # Clicks the dropdown to reveal comparison types (=, >, <)
    def click_type_total_project_button(self):
        self.wait_type_total_project_button()
        self.get_type_total_project_button().click()
        self.logs.info("Type Of Total Project Button Clicked")

    # Selects the required comparison type from the dropdown
    def click_type_total_project(self, project_total_type):
        self.wait_type_total_project(project_total_type)
        for total_option in self.get_type_total_project(project_total_type):
            if total_option.text.strip() == project_total_type:  # Match the text exactly
                total_option.click()
                break
        self.logs.info("Total Project Type Clicked")

    # Inputs the billing amount in the text field
    def click_text_field_total_project_billing(self, text_field_total_project_billing):
        self.wait_text_field_total_project_billing()
        self.get_text_field_total_project_billing().send_keys(text_field_total_project_billing)
        self.logs.info("Entered Total Project Billing Values")

    # High-level method to apply the total project billing filter
    def total_project_billing(self, project_total_type, text_field_total_project_billing):
        # self.help.click_filter()  # Expand filter section
        self.click_total_project_billing()  # Expand 'Total Project Billing' section
        self.click_type_total_project_button() # Opens dropdown
        self.click_type_total_project(project_total_type)  # Choose comparison type
        self.click_text_field_total_project_billing(text_field_total_project_billing)  # Input billing value
        self.logs.info("Filtered Total Project Billing")  # Final log entry for the flow

class Estimated_Project_Billing(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    # XPath locators for interacting with 'Estimated Project Billing' filter section
    select_estimated_project_billing = "//span[@class='ant-collapse-header-text']//span[contains(text(),'Estimated Project Billing')]"
    select_type_estimated_project_button = "(//div[@class='ant-select-selector'])[5]"
    select_type_estimated_project = "(//div[@class = 'ant-select-item-option-content'][normalize-space()='{}'])[2]"
    select_text_field_estimated_project_billing = "(//input[@type='text'])[6]"

    # Waits until the 'Estimated Project Billing' header is clickable
    def wait_estimated_project_billing(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_estimated_project_billing)

    # Waits until the dropdown button to select billing type is clickable
    def wait_type_estimated_project_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_type_estimated_project_button)

    # Waits until the desired billing type option is clickable
    def wait_type_estimated_project(self, project_estimated_type):
        self.wait_for_clickability_of_element(By.XPATH,
                                              self.select_type_estimated_project.format(project_estimated_type))

    # Waits until the estimated billing value text field is ready for input
    def wait_text_field_estimated_project_billing(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_text_field_estimated_project_billing)

    # Returns the 'Estimated Project Billing' header element
    def get_estimated_project_billing(self):
        return self.driver.find_element(By.XPATH, self.select_estimated_project_billing)

    # Returns the dropdown button to select billing type
    def get_type_estimated_project_button(self):
        return self.driver.find_element(By.XPATH, self.select_type_estimated_project_button)

    # Returns a list of matching billing type option elements
    def get_type_estimated_project(self, project_estimated_type):
        return self.driver.find_elements(By.XPATH, self.select_type_estimated_project.format(project_estimated_type))

    # Returns the input field element for billing value
    def get_text_field_estimated_project_billing(self):
        return self.driver.find_element(By.XPATH, self.select_text_field_estimated_project_billing)

    # Clicks the 'Estimated Project Billing' collapsible filter section
    def click_estimated_project_billing(self):
        self.wait_estimated_project_billing()
        self.get_estimated_project_billing().click()
        self.logs.info("Estimated Project Button Clicked")

    # Clicks the dropdown to show billing type options
    def click_type_estimated_project_button(self):
        self.wait_type_estimated_project_button()
        self.get_type_estimated_project_button().click()
        self.logs.info("Type Of Estimated Project Button Clicked")

    # Selects the correct billing type option based on user input
    def click_type_estimated_project(self, project_estimated_type):
        self.wait_type_estimated_project(project_estimated_type)
        for option in self.get_type_estimated_project(project_estimated_type):
            if option.text.strip() == project_estimated_type:
                option.click()
                break
        self.logs.info("Estimated Project Type Clicked")

    # Enters the estimated billing amount into the input field
    def click_text_field_estimated_project_billing(self, text_field_estimated_project_billing):
        self.wait_text_field_estimated_project_billing()
        self.get_text_field_estimated_project_billing().send_keys(text_field_estimated_project_billing)
        self.logs.info("Entered Total Project Billing Values")

    # Full workflow for applying the Estimated Project Billing filter
    def estimated_project_billing(self, project_estimated_type, text_field_estimated_project_billing):
        # self.help.click_filter()  # Clicks global filter button (from Filters class)
        self.click_estimated_project_billing()  # Expands the section
        self.click_type_estimated_project_button()  # Opens dropdown
        self.click_type_estimated_project(project_estimated_type)  # Selects type
        self.click_text_field_estimated_project_billing(text_field_estimated_project_billing)  # Enters value
        self.logs.info("Filtered Estimated Project Billing") # Final log entry for the flow

class Cancel_Filter(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.help = Filters(driver)  # Create instance of Filters class to reuse filter logic

    select_cancel_button =  "//span[normalize-space()='playlist_remove']"

    def wait_cancel(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_cancel_button)

    def get_cancel(self):
        return self.driver.find_element(By.XPATH, self.select_cancel_button)

    def click_cancel(self):
        self.wait_cancel()
        self.get_cancel().click()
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
    def wait_filter_submit_button(self):
        self.wait_for_clickability_of_element(By.XPATH, self.filter_submit_button)

    # Returns the submit button WebElement
    def get_filter_submit_button(self):
        return self.driver.find_element(By.XPATH, self.filter_submit_button)

    # Performs the click action on the filter's submit button
    def click_apply_filter_button(self):
        self.wait_filter_submit_button()  # Waits for button to be interactable
        self.get_filter_submit_button().click()  # Clicks the button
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
        if type_order_name or text_order_name:
            self.on.order_name(type_order_name, text_order_name)
        if type_client_name or text_client_name:
            self.cn.client_name(type_order_name, text_client_name)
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

