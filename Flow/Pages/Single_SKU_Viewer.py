import time

import logging
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from test.libregrtest.cmdline import DESCRIPTION
from tkinter import Image
from webdriver_manager.core import driver


class SKU_Viewer(baseclass):
    # Initialize logger with INFO level for capturing execution details
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Initialize baseclass for utility methods
        self.driver = driver  # Store the driver instance for use within this class

    # XPath/CSS locators for SKU Viewer page elements
    select_single_view = "//button[2]"
    select_list_view = "//button[1]"
    select_enter_attribute_name = "//input[@placeholder='Enter attribute name']"
    select_details_button = "//span[@class='ao-sub-heading']"
    select_information = "//div[contains(@class,'ant-tabs-content-holder')]//button[1]"
    select_knowledgebase = "//div[contains(@class,'ant-tabs-content-holder')]//button[1]"
    select_previous_page = ".iconify.iconify--weui.disable-html"  # CSS selector
    select_next_page = "(//*[name()='svg'][@role='img'])[84]"

    def click_single_view(self):
        """Wait until the Single View button is clickable."""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_single_view)

    def single_view_click(self):
        """Click on the Single View button."""
        try:
            self.click_single_view().click()
            self.logs.info("Clicked on Single View")
        except Exception as e:
            self.logs.error(f"Error occurred while clicking on Single View button. Error: {e}")
            raise

# Class to handle actions for editing the SKU Grid View in the UI
class Edit_Single_View(baseclass):
    # Initialize logger with INFO level for capturing execution details
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Initialize baseclass for utility methods
        self.driver = driver  # Store the driver instance
        self.help = SKU_Viewer(driver)  # Access SKU Viewer methods

    # XPath locator for the Edit button
    edit = "//span[normalize-space()='Edit']"

    def click_edit(self):
        """Wait until the Edit button is clickable."""
        return self.wait_for_clickability_of_element(By.XPATH, self.edit)

    def edit_single_view(self):
        """Navigate to SKU Grid View and open it in edit mode."""
        try:
            self.help.single_view_click()  # Switch to Single View first
            self.click_edit().click()      # Click Edit button
            self.logs.info("Opened the SKU Grid View in edit mode.")
        except Exception as e:
            self.logs.error(f"Failed to open SKU Grid View in edit mode: {e}")
            raise

# Class to manage Single Viewer operations
class Single_Viewer(baseclass):

    # Nested class to manage mandatory attributes in Single Viewer
    class Mandatory_Attributes(baseclass):

        # Initialize logger with INFO level
        logs = utils.logger(loglevel=logging.INFO)

        def __init__(self, driver):
            super().__init__(driver)  # Initialize baseclass utilities
            self.driver = driver      # Store driver instance

        # Nested class to handle the Description attribute
        class Description(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass utilities
                self.driver = driver      # Store driver instance
                self.logs = logs          # Use logger from parent

            # XPath locator for the Description textarea
            select_description = "//div[@id='Description']//child::textarea"

            def input_description(self):
                """Wait until the Description textarea is visible."""
                return self.wait_for_visibility_of_element(By.XPATH, self.select_description)

            def description(self, description):
                """Clear and input a new description text."""
                try:
                    text_area = self.input_description()
                    text_area.send_keys(Keys.CONTROL + "a")  # Select all text
                    text_area.send_keys(Keys.DELETE)          # Delete selected text
                    text_area.send_keys(description)          # Input new description
                    self.logs.info("Description was added successfully.")
                except Exception as e:
                    self.logs.error(f"Error while adding description: {e}")
                    raise

        # Nested class to handle Style Note input
        class Style_Note(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass utilities
                self.driver = driver  # Store driver instance
                self.logs = logs  # Use logger from parent

            # XPath locator for the Style Note textarea
            select_style_note = "//div[@id='styleNote']//child::textarea"

            def click_styleNote(self):
                """Wait until the Style Note textarea is visible."""
                return self.wait_for_visibility_of_element(By.XPATH, self.select_style_note)

            def style_note(self, style_note):
                """Clear and input a new Style Note."""
                try:
                    text_area = self.click_styleNote()
                    text_area.send_keys(Keys.CONTROL + "a")  # Select all text
                    text_area.send_keys(Keys.DELETE)  # Delete selected text
                    text_area.send_keys(style_note)  # Input new style note
                    self.logs.info("Style Note was added successfully.")
                except Exception as e:
                    self.logs.error(f"Error while adding Style Note: {e}")
                    raise

        # Nested class to handle Material and Care input
        class Material_And_Core(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass utilities
                self.driver = driver  # Store driver instance
                self.logs = logs  # Use logger from parent

            # XPath locator for the Material and Care textarea
            select_material_and_core = "//div[@id='materialAndCare']//child::textarea"

            def click_material_and_core(self):
                """Wait until the Material and Care textarea is visible."""
                return self.wait_for_visibility_of_element(By.XPATH, self.select_material_and_core)

            def material_and_core(self, material_and_core):
                """Clear and input a new Material and Care value."""
                try:
                    text_area = self.click_material_and_core()
                    text_area.send_keys(Keys.CONTROL + "a")  # Select all text
                    text_area.send_keys(Keys.DELETE)  # Delete selected text
                    text_area.send_keys(material_and_core)  # Input new value
                    self.logs.info("Material and Core was added successfully.")
                except Exception as e:
                    self.logs.error(f"Error while adding Material and Core: {e}")
                    raise

        # Nested class to handle adding or editing the "Size and Fit" section in Single Viewer
        class Size_And_Fit(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Call baseclass constructor for utility methods
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Use shared logger instance

            # XPath locator for the "Size and Fit" textarea
            select_size_and_fit = "//div[@id='sizeAndFit']//child::textarea"

            # Wait until the "Size and Fit" textarea is visible
            def input_size_and_fit(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_size_and_fit)

            # Clear existing text and input new "Size and Fit" content
            def size_and_fit(self, size_and_fit):
                try:
                    text_area = self.input_size_and_fit()
                    text_area.send_keys(Keys.CONTROL + "a")  # Select all existing text
                    text_area.send_keys(Keys.DELETE)         # Delete selected text
                    text_area.send_keys(size_and_fit)        # Enter new text
                    self.logs.info("Size and Fit was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding size and fit. Error: {e}")
                    raise

        # Nested class to handle adding or updating the "Product Display Name" in Single Viewer
        class Product_Display_Name(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Call baseclass constructor for utility methods
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Use shared logger instance

            # XPath locator for the "Product Display Name" textarea
            select_product_display_name = "//div[@id='productDisplayName']//child::textarea"

            # Wait until the "Product Display Name" textarea is visible
            def input_product_display_name(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_product_display_name)

            # Clear existing text and enter new "Product Display Name"
            def product_display_name(self, product_display_name):
                try:
                    text_area = self.input_product_display_name()
                    text_area.send_keys(Keys.CONTROL + "a")  # Select all existing text
                    text_area.send_keys(Keys.DELETE)  # Delete selected text
                    text_area.send_keys(product_display_name)  # Type new name
                    self.logs.info("Product Display Name was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding product display name. Error: {e}")
                    raise

        # Handles adding or updating the "List View Name" in Single Viewer
        class List_View_Name(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Call baseclass constructor for utility methods
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Use shared logger instance

            # XPath locator for the "List View Name" textarea
            select_list_view_name = "//div[@id='listViewName']//child::textarea"

            # Wait until the "List View Name" textarea is visible
            def input_list_view_name(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_list_view_name)

            # Clear existing text and enter new "List View Name"
            def list_view_name(self, list_view_name):
                try:
                    text_area = self.input_list_view_name()
                    text_area.send_keys(Keys.CONTROL + "a")  # Select all text
                    text_area.send_keys(Keys.DELETE)  # Delete selected text
                    text_area.send_keys(list_view_name)  # Type new name
                    self.logs.info("List View Name was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding list view name. Error: {e}")
                    raise

        # Nested class to handle adding or updating the "Comments" field in Single Viewer
        class Comments(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Call baseclass constructor for utility methods
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Use shared logger instance

            # XPath locator for the "Comments" textarea
            select_comments = "//div[@id='comments']//child::textarea"

            # Wait until the "Comments" textarea is visible
            def input_comments(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_comments)

            # Clear existing text and enter new comments
            def comments(self, comments):
                try:
                    text_area = self.input_comments()
                    text_area.send_keys(Keys.CONTROL + "a")  # Select all text
                    text_area.send_keys(Keys.DELETE)  # Delete selected text
                    text_area.send_keys(comments)  # Type new comments
                    self.logs.info("Comments was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding comments. Error: {e}")
                    raise

        # Nested class to handle adding or updating the "Product Name" field in Single Viewer
        class Product_Name(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Call baseclass constructor for utility methods
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Use shared logger instance

            # XPath locator for the "Product Name" textarea
            select_product_name = "//div[@id='productName']//child::textarea"

            # Wait until the "Product Name" textarea is visible
            def click_product_name(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_product_name)

            # Clear existing text and enter new product name
            def product_name(self, product_name):
                try:
                    text_area = self.click_product_name()
                    text_area.send_keys(Keys.CONTROL + "a")  # Select all text
                    text_area.send_keys(Keys.DELETE)         # Delete selected text
                    text_area.send_keys(product_name)        # Type new product name
                    self.logs.info("Product Name was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding product name. Error: {e}")

        # Handles selecting an "Occasion" from a dropdown in Single Viewer
        class Occasion(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Call baseclass constructor for utility methods
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Use shared logger instance

            # XPath locator for the occasion dropdown and its options
            select_occasion = "//div[@id='Occasion']//span[@class='ant-select-selection-wrap']"
            select_occasion_type = "//div[contains(text(),'{}')]"

            # Wait until the occasion dropdown is clickable
            def click_occasion(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_occasion)

            # Wait until the given occasion type option is clickable
            def click_occasion_type(self, occasion_type):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_occasion_type.format(occasion_type))

            # Click on the occasion dropdown
            def occasion_click(self):
                self.click_occasion().click()
                self.logs.info("Occasion dropdown clicked")

            # Click on a specific occasion type
            def occasion_type_click(self, occasion_type):
                self.click_occasion_type(occasion_type).click()
                self.logs.info("Occasion type selected")

            # Main method to select an occasion
            def occasion(self, occasion_type):
                try:
                    self.occasion_click()  # Open dropdown
                    self.occasion_type_click(occasion_type)  # Select type
                    self.logs.info("Occasion was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding occasion. Error: {e}")
                    raise

        # Nested class to handles selecting a "Sleeve Length" from a dropdown in Single Viewer
        class Sleeve_Length(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Call baseclass constructor for utility methods
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Use shared logger instance

            # XPath locators for sleeve length dropdown and its options
            select_sleeve_length = "//div[@id='Sleeve Length']//span[@class='ant-select-selection-wrap']"
            select_sleeve_length_type = "//div[contains(text(),'{}')]"

            # Wait until the sleeve length dropdown is clickable
            def click_sleeve_length(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_sleeve_length)

            # Wait until the given sleeve length option is clickable
            def click_sleeve_length_type(self, sleeve_length_type):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_sleeve_length_type.format(sleeve_length_type))

            # Click on the sleeve length dropdown
            def sleeve_length_click(self):
                self.click_sleeve_length().click()
                self.logs.info("Sleeve length button clicked")

            # Click on a specific sleeve length type
            def sleeve_length_type_click(self, sleeve_length_type):
                self.click_sleeve_length_type(sleeve_length_type).click()
                self.logs.info("Sleeve length type selected")

            # Main method to select a sleeve length
            def sleeve_length(self, sleeve_length_type):
                try:
                    self.sleeve_length_click()                   # Open dropdown
                    self.sleeve_length_type_click(sleeve_length_type) # Select option
                    self.logs.info("Sleeve length was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding sleeve. Error: {e}")

        # Nested class to select a "Neck" type from a dropdown in Single Viewer
        class Neck(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Call baseclass constructor for utility methods
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Use shared logger instance

            # XPath locators for neck dropdown and its options
            select_neck = "//div[@id='Neck']//span[@class='ant-select-selection-wrap']"
            select_neck_type = "//div[contains(text(),'{}')]"

            # Wait until the neck dropdown is clickable
            def click_neck(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_neck)

            # Wait until the given neck type option is clickable
            def click_neck_type(self, neck_type):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_neck_type.format(neck_type))

            # Click on the neck dropdown
            def neck_click(self):
                self.click_neck().click()
                self.logs.info("Neck button clicked")

            # Click on a specific neck type
            def neck_type_click(self, neck_type):
                self.click_neck_type(neck_type).click()
                self.logs.info("Neck type selected")

            # Main method to select a neck type
            def neck(self, neck_type):
                try:
                    self.neck_click()  # Open dropdown
                    self.neck_type_click(neck_type)  # Select option
                    self.logs.info("Neck was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding neck. Error: {e}")
                    raise

        # Nested class to handle selecting "Add-Ons" options from a dropdown in Single Viewer
        class Add_Ons(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Call baseclass constructor for utility methods
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Use shared logger instance

            # XPath locators for Add-Ons dropdown and its options
            select_add_ons = "//div[@id='Add-Ons']//span[@class='ant-select-selection-wrap']"
            select_add_ons_type = "//div[contains(normalize-space(text()),'{}')]"

            # Wait until the Add-Ons dropdown is clickable
            def click_add_ons(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_add_ons)

            # Wait until the given Add-Ons type option is clickable
            def click_add_ons_type(self, add_ons_type):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_add_ons_type.format(add_ons_type))

            # Click on the Add-Ons dropdown
            def add_ons_click(self):
                self.click_add_ons().click()
                self.logs.info("Add-Ons button clicked")

            # Click on a specific Add-Ons type
            def add_ons_type_click(self, add_ons_type):
                self.click_add_ons_type(add_ons_type).click()
                self.logs.info("Add-Ons type selected")

            # Main method to select an Add-Ons type
            def add_ons(self, add_ons_type):
                try:
                    self.add_ons_click()  # Open dropdown
                    self.add_ons_type_click(add_ons_type)  # Select option
                    self.logs.info("Add-Ons was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding Add-Ons. Error: {e}")
                    raise

        # Nested class to handle selecting "Top Fabric" options from a dropdown in Single Viewer
        class Top_Fabric(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Call baseclass constructor for utility methods
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Use shared logger instance

            # XPath locators for Top Fabric dropdown and its options
            select_top_fabric = "//div[@id='Top Fabric']//div[@class='ant-select-selector']"
            select_top_fabric_type = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[1]"

            # Wait until the Top Fabric dropdown is clickable
            def click_top_fabric(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_top_fabric)

            # Wait until the given Top Fabric type option is clickable
            def click_top_fabric_type(self, top_fabric_type):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_top_fabric_type.format(top_fabric_type))

            # Click on the Top Fabric dropdown
            def top_fabric_click(self):
                self.click_top_fabric().click()
                self.logs.info("Top Fabric dropdown clicked")

            # Click on a specific Top Fabric type using JavaScript (to ensure visibility and click)
            def top_fabric_type_click(self, top_fabric_type):
                element = self.click_top_fabric_type(top_fabric_type)
                # Scroll into view and click via JavaScript to avoid interception issues
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Top Fabric type selected")

            # Main method to select a Top Fabric type
            def top_fabric(self, top_fabric_type):
                try:
                    self.top_fabric_click()               # Open dropdown
                    self.top_fabric_type_click(top_fabric_type) # Select option
                    self.logs.info("Top Fabric was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding top fabric. Error: {e}")
                    raise

        # Nested class to handle selecting "Bottom Fabric" options from a dropdown in Single Viewer
        class Bottom_Fabric(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Initialize baseclass with driver
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Store logger instance for logging actions

            # XPath locators for Bottom Fabric dropdown and specific option
            select_bottom_fabric = "//div[@id='Bottom Fabric']//div[@class='ant-select-selector']"
            select_bottom_fabric_type = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[2]"

            # Wait until the Bottom Fabric dropdown is clickable
            def click_bottom_fabric(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_fabric)

            # Wait until a specific Bottom Fabric type option is clickable
            def click_bottom_fabric_type(self, bottom_fabric_type):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_fabric_type.format(bottom_fabric_type))

            # Click to open the Bottom Fabric dropdown
            def bottom_fabric_click(self):
                self.click_bottom_fabric().click()
                self.logs.info("Bottom Fabric button clicked")

            # Click on a specific Bottom Fabric type option using JavaScript
            def bottom_fabric_type_click(self, bottom_fabric_type):
                element = self.click_bottom_fabric_type(bottom_fabric_type)
                # Scroll into view and click to avoid element not interactable issues
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Bottom Fabric type selected")

            # Main method to choose a Bottom Fabric type
            def bottom_fabric(self, bottom_fabric_type):
                try:
                    self.bottom_fabric_click()                     # Open dropdown
                    self.bottom_fabric_type_click(bottom_fabric_type) # Select desired option
                    self.logs.info("Bottom fabric was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding bottom fabric. Error: {e}")
                    raise


        # Nested class to handle selecting "Bottom Type" options from a dropdown in Single Viewer
        class Bottom_Type(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Initialize baseclass with driver
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Store logger instance for logging actions

            # XPath locators for Bottom Type dropdown and specific option
            select_bottom_type = "//div[@id='Bottom Type']//div[@class='ant-select-selector']"
            select_bottom_type_options = "//div[contains(text(),'{}')]"

            # Wait until the Bottom Type dropdown is clickable
            def click_bottom_type(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_type)

            # Wait until a specific Bottom Type option is clickable
            def click_bottom_type_options(self, bottom_type_options):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_type_options.format(bottom_type_options))

            # Click to open the Bottom Type dropdown
            def bottom_type_click(self):
                self.click_bottom_type().click()
                self.logs.info("Bottom Type button clicked")

            # Click on a specific Bottom Type option using JavaScript
            def bottom_type_options_click(self, bottom_type_options):
                element = self.click_bottom_type_options(bottom_type_options)
                # Scroll into view and click to avoid element not interactable issues
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Bottom Type options selected")

            # Main method to choose a Bottom Type
            def bottom_type(self, bottom_type_options):
                try:
                    self.bottom_type_click()                         # Open dropdown
                    self.bottom_type_options_click(bottom_type_options) # Select desired option
                    self.logs.info("Bottom Type options were added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding bottom type. Error: {e}")
                    raise

        # Nested class to handle selecting "Top Type" options from a dropdown in Single Viewer
        class Top_Type(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Initialize baseclass with driver
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Store logger instance for logging actions

            # XPath locators for Top Type dropdown and specific option
            select_top_type = "//div[@id='Top Type']//div[@class='ant-select-selector']"
            select_top_type_options = "//div[contains(text(),'{}')]"

            # Wait until the Top Type dropdown is clickable
            def click_top_type(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_top_type)

            # Wait until a specific Top Type option is clickable
            def click_top_type_options(self, top_type_options):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_top_type_options.format(top_type_options))

            # Click to open the Top Type dropdown
            def top_type_click(self):
                self.click_top_type().click()
                self.logs.info("Top Type button clicked")

            # Click on a specific Top Type option using JavaScript
            def top_type_options_click(self, top_type_options):
                element = self.click_top_type_options(top_type_options)
                # Scroll into view and click to handle elements outside viewport
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Top Type options selected")

            # Main method to choose a Top Type
            def top_type(self, top_type_options):
                try:
                    self.top_type_click()                        # Open dropdown
                    self.top_type_options_click(top_type_options) # Select desired option
                except Exception as e:
                    self.logs.error(f"Error occurred while adding top type. Error: {e}")
                    raise

        # Nested class to handle selecting "Bottom Pattern" options from a dropdown in Single Viewer
        class Bottom_Pattern(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass with driver
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Store logger instance for logging actions

            # XPath locators for Bottom Pattern dropdown and specific option
            select_bottom_pattern = "//div[@id='Bottom Pattern']//div[@class='ant-select-selector']"
            select_bottom_pattern_options = "(//div[contains(text(),'{}')])[1]"

            # Wait until the Bottom Pattern dropdown is clickable
            def click_bottom_pattern(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_pattern)

            # Wait until a specific Bottom Pattern option is clickable
            def click_bottom_pattern_options(self, bottom_pattern_options):
                return self.wait_for_clickability_of_element(
                    By.XPATH, self.select_bottom_pattern_options.format(bottom_pattern_options))

            # Click to open the Bottom Pattern dropdown
            def bottom_pattern_click(self):
                self.click_bottom_pattern().click()
                self.logs.info("Bottom Pattern button clicked")

            # Click on a specific Bottom Pattern option using JavaScript
            def bottom_pattern_options_click(self, bottom_pattern_options):
                element = self.click_bottom_pattern_options(bottom_pattern_options)
                # Scroll into view and click using JS to handle hidden elements
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Bottom Pattern options selected")

            # Main method to choose a Bottom Pattern
            def bottom_pattern(self, bottom_pattern_options):
                try:
                    self.bottom_pattern_click()  # Open dropdown
                    self.bottom_pattern_options_click(bottom_pattern_options)  # Select desired option
                    self.logs.info("Bottom Pattern options were added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding bottom pattern. Error: {e}")
                    raise

        # Nested class to handle selecting "Top Pattern" options from a dropdown in Single Viewer
        class Top_Pattern(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Initialize baseclass with driver
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Store logger instance for logging actions

            # XPath locators for Top Pattern dropdown and specific option
            select_top_pattern = "//div[@id='Top Pattern']//div[@class='ant-select-selector']"
            select_top_pattern_options = "(//div[contains(text(),'{}')])[2]"

            # Wait until the Top Pattern dropdown is clickable
            def click_top_pattern(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_top_pattern)

            # Wait until a specific Top Pattern option is clickable
            def click_top_pattern_options(self, top_pattern_options):
                return self.wait_for_clickability_of_element(
                    By.XPATH, self.select_top_pattern_options.format(top_pattern_options)
                )

            # Click to open the Top Pattern dropdown
            def top_pattern_click(self):
                self.click_top_pattern().click()
                self.logs.info("Top Pattern button clicked")

            # Click on a specific Top Pattern option using JavaScript
            def top_pattern_options_click(self, top_pattern_options):
                element = self.click_top_pattern_options(top_pattern_options)
                # Scroll into view and click using JS to handle hidden elements
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Top Pattern options selected")

            # Main method to choose a Top Pattern
            def top_pattern(self, top_pattern_options):
                try:
                    self.top_pattern_click()                         # Open dropdown
                    self.top_pattern_options_click(top_pattern_options) # Select desired option
                    self.logs.info("Top Pattern options were added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding top pattern. Error: {e}")
                    raise

        # Nested class to handle entering "Body or Garment Size" value in a text area within Single Viewer
        class Body_Or_Garment_Size(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Initialize baseclass with driver
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Store logger instance

            # XPath locator for the Body or Garment Size text area
            select_body_or_garment_size = "//div[@id='Body or Garment Size']//child::textarea"

            # Wait until the text area is visible
            def click_body_or_garment_size(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_body_or_garment_size)

            # Main method to clear and enter new Body or Garment Size
            def body_or_garment_size(self, body_or_garment_size):
                try:
                    text_area = self.click_body_or_garment_size()  # Locate text area
                    # Clear existing text
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    # Enter new size
                    text_area.send_keys(body_or_garment_size)
                    self.logs.info("Body or Garment size was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding body or garment size. Error: {e}")
                    raise

        # Nested class to handle entering "Brand Name" value in a text area within Single Viewer
        class Brand_Name(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass with driver
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Store logger instance

            # XPath locator for the Gender text area
            select_brand_name = "//div[@id='brandName']//child::textarea"

            # Wait until the text area is visible
            def click_brand_name(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_brand_name)

            # Main method to clear and enter new Brand Name value
            def brand_name(self, brand_name):
                try:
                    text_area = self.click_brand_name()
                    # Clear existing text
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    # Enter new gender
                    text_area.send_keys(brand_name)
                    self.logs.info("Brand name was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding brand name. Error: {e}")
                    raise


        # Nested class to handle entering "Gender" value in a text area within Single Viewer
        class Gender(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Initialize baseclass with driver
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Store logger instance

            # XPath locator for the Gender text area
            select_gender = "//div[@id='gender']//child::textarea"

            # Wait until the text area is visible
            def click_gender(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_gender)

            # Main method to clear and enter new Gender value
            def gender(self, gender):
                try:
                    text_area = self.click_gender()  # Locate text area
                    # Clear existing text
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    # Enter new gender
                    text_area.send_keys(gender)
                    self.logs.info("Gender was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding gender. Error: {e}")
                    raise

        # Nested class to handle entering "Usage" value in a text area within Single Viewer
        class Usage(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass with driver
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Store logger instance

            # XPath locator for the Usage text area
            select_usage = "//div[@id='usage']//child::textarea"

            # Wait until the text area is visible
            def click_usage(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_usage)

            # Main method to clear and enter new Usage value
            def usage(self, usage):
                try:
                    text_area = self.click_usage()  # Locate text area
                    # Clear existing text
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    # Enter new usage
                    text_area.send_keys(usage)
                    self.logs.info("Usage was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding usage. Error: {e}")
                    raise

        # Nested class to handle entering "Quantity" value in an input field within Single Viewer
        class Quantity(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass with driver
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Store logger instance

            # XPath locator for the Quantity input field
            select_quantity = "//div[@id='Quantity ']//child::input"

            # Wait until the input field is visible
            def click_quantity(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_quantity)

            # Main method to clear and enter new Quantity value
            def quantity(self, quantity):
                try:
                    text_area = self.click_quantity()  # Locate input field
                    # Clear existing text
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    # Enter new quantity
                    text_area.send_keys(quantity)
                    self.logs.info("Quantity was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding quantity. Error: {e}")
                    raise

        # Nested class to handle entering "Price" value in an input field within Single Viewer
        class Price(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)   # Initialize baseclass with driver
                self.driver = driver       # Store WebDriver instance
                self.logs = logs           # Store logger instance

            # XPath locator for the Price input field
            select_price = "//div[@id='Price ']//child::input"

            # Wait until the input field is visible
            def click_price(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_price)

            # Main method to clear and enter new Price value
            def price(self, price):
                try:
                    text_area = self.click_price()  # Locate input field
                    # Clear existing text
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    # Enter new price
                    text_area.send_keys(price)
                    self.logs.info("Price was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding price. Error: {e}")
                    raise

    # Handles editing all mandatory attributes in the Single Viewer page
        class Edit_Mandatory_Attributes(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass with driver
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Store logger instance
                self.edit = Edit_Single_View(driver)  # Instance to trigger edit mode in Single Viewer

                # List of all mandatory attribute names as defined in the application
                mandatory_attributes = [ "description", "style_note", "material_and_core", "size_and_fit", "product_display_name", "list_view_name", "comments", "product_name",
                                     "occasion", "sleeve_length", "neck", "add_ons", "top_fabric", "bottom_fabric", "bottom_type", "top_type", "bottom_pattern", "top_pattern",
                                     "body_or_garment_size", "brand_name", "gender", "usage", "quantity", "price"]

                # Dynamically create and attach each attribute's class instance to this object
                for attribute in mandatory_attributes:
                    words = attribute.split("_")  # Split by underscore (e.g., "style_note" → ["style", "note"])
                    capitalized_words = [word.capitalize() for word in words]  # Capitalize each word
                    class_name = "_".join(capitalized_words)  # Join into PascalCase with underscores (e.g., "Style_Note")

                # Get class reference from Single_Viewer.Mandatory_Attributes and create its instance
                    class_ref = getattr(Single_Viewer.Mandatory_Attributes, class_name)
                    setattr(self, attribute, class_ref(driver, logs))  # Assign instance to self

            # Edits all mandatory attributes sequentially
            def edit_mandatory_attributes(self, description, style_note, material_and_core, size_and_fit, product_display_name, list_view_name, comments, product_name,
                                                  occasion_type, sleeve_length_type, neck_type, add_ons_type, top_fabric_type, bottom_fabric_type, bottom_type_options,
                                                  top_type_options, bottom_pattern_options, top_pattern_options, body_or_garment_size, brand_name, gender, usage, quantity, price):

                # Fill in each attribute's value
                self.description.description(description)
                self.style_note.style_note(style_note)
                self.material_and_core.material_and_core(material_and_core)
                self.size_and_fit.size_and_fit(size_and_fit)
                self.product_display_name.product_display_name(product_display_name)
                self.list_view_name.list_view_name(list_view_name)
                self.comments.comments(comments)
                self.product_name.product_name(product_name)
                self.occasion.occasion(occasion_type)
                self.sleeve_length.sleeve_length(sleeve_length_type)
                self.neck.neck(neck_type)
                self.add_ons.add_ons(add_ons_type)
                self.top_fabric.top_fabric(top_fabric_type)
                self.bottom_fabric.bottom_fabric(bottom_fabric_type)
                self.bottom_type.bottom_type(bottom_type_options)
                self.top_type.top_type(top_type_options)
                self.bottom_pattern.bottom_pattern(bottom_pattern_options)
                self.top_pattern.top_pattern(top_pattern_options)
                self.body_or_garment_size.body_or_garment_size(body_or_garment_size)
                self.brand_name.brand_name(brand_name)
                self.gender.gender(gender)
                self.usage.usage(usage)
                self.quantity.quantity(quantity)
                self.price.price(price)

    class Optional_Attributes(baseclass):

        # Initialize logger with INFO level
        logs = utils.logger(loglevel=logging.INFO)

        # Constructor: accepts the Selenium WebDriver instance
        def __init__(self, driver):
            super().__init__(driver)  # Call to baseclass constructor for utility methods
            self.driver = driver  # Assign driver for local use in this class

        # Nested class to handle the "Bottom Closure" dropdown selection
        class Bottom_Closure(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass with driver
                self.driver = driver
                self.logs = logs

            # XPath locators for dropdown and options
            select_bottom_closure = "//div[@id='Bottom Closure']//div[@class='ant-select-selector']"
            select_bottom_closure_type = "//div[contains(text(),'{}')]"

            # Wait until the "Bottom Closure" dropdown is clickable
            def click_bottom_closure(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_closure)

            # Wait until the given closure type option is clickable
            def click_bottom_closure_type(self, bottom_closure_options):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_closure_type.format(bottom_closure_options))

            # Click the dropdown
            def bottom_closure_click(self):
                self.click_bottom_closure().click()
                self.logs.info("Bottom closure button clicked")

            # Select the given closure type
            def bottom_closure_type_click(self, bottom_closure_options):
                element = self.click_bottom_closure_type(bottom_closure_options)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Bottom closure type selected")

            # Main method to set the bottom closure
            def bottom_closure(self, bottom_closure_options):
                try:
                    self.bottom_closure_click()
                    self.bottom_closure_type_click(bottom_closure_options)
                    self.logs.info("Bottom closure was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding bottom_closure. Error: {e}")
                    raise

        # Nested class to handle entering text in the "Wash Care" field
        class Wash_Care(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass with driver
                self.driver = driver
                self.logs = logs

            # XPath locator for the wash care text area
            select_wash_care = "//div[@id='Wash Care']//child::textarea"

            # Wait until the wash care text area is visible
            def click_wash_care(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_wash_care)

            # Enter the wash care instructions
            def wash_care(self, wash_care):
                try:
                    text_area = self.click_wash_care()
                    text_area.send_keys(Keys.CONTROL + "a")  # Select existing text
                    text_area.send_keys(Keys.DELETE)  # Clear it
                    text_area.send_keys(wash_care)  # Enter new text
                    self.logs.info("Wash care was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding wash_care. Error: {e}")
                    raise

        # Nested class to handle entering text in the "Sustainable" field
        class Sustainable(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Initialize baseclass with driver
                self.driver = driver
                self.logs = logs

            # XPath locator for the sustainable text area
            select_sustainable = "//div[@id='Sustainable']//child::textarea"

            # Wait until the sustainable text area is visible
            def input_sustainable(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_sustainable)

            # Enter the sustainable details
            def sustainable(self, sustainable):
                try:
                    text_area = self.input_sustainable()
                    text_area.send_keys(Keys.CONTROL + "a")  # Select existing text
                    text_area.send_keys(Keys.DELETE)         # Clear it
                    text_area.send_keys(sustainable)         # Enter new text
                    self.logs.info("Sustainable was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding sustainable. Error: {e}")
                    raise

        # Nested class to handle the Character dropdown selection
        class Character(baseclass):
            # Constructor: initializes driver and logger
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            # XPaths for the Character field and its options
            select_character_field = "//div[@id='Character']//div[@class='ant-select-selector']"
            select_character = "//div[@class='ant-select-item-option-content'][normalize-space()='{}']"

            # Wait until Character field is clickable
            def click_character_field(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_character_field)

            # Wait until specific Character option is clickable
            def click_character_type(self, character):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_character.format(character))

            # Click on Character field
            def character_field_click(self):
                self.click_character_field().click()
                self.logs.info("Character button was clicked")

            # Select the specified Character type
            def character_type_click(self, character):
                element = self.click_character_type(character)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Character type was selected")

            # Main method to set Character type
            def character(self, character):
                try:
                    self.character_field_click()
                    self.character_type_click(character)
                    self.logs.info("Character type was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding character. Error: {e}")
                    raise

        # Nested class to handle Multipack Set dropdown selection
        class Multipack_Set(baseclass):
            # Constructor: initializes driver and logger
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            # XPaths for the Multipack Set field and its options
            select_multipack_set = "//div[@id='Multipack Set']//div[@class='ant-select-selector']"
            select_multipack_set_type = "//div[@title='{}']"

            # Wait until Multipack Set dropdown is clickable
            def click_multipack_set(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_multipack_set)

            # Wait until specific Multipack Set option is clickable
            def click_multipack_set_type(self, multipack_set_options):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_multipack_set_type.format(multipack_set_options))

            # Click the Multipack Set dropdown
            def multipack_set_click(self):
                self.click_multipack_set().click()
                self.logs.info("Multipack set button clicked")

            # Select the given Multipack Set option
            def multipack_set_type_click(self, multipack_set_options):
                element = self.click_multipack_set_type(multipack_set_options)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Multipack set type was selected")

            # Main method to set Multipack option
            def multipack_set(self, multipack_set_options):
                try:
                    self.multipack_set_click()
                    self.multipack_set_type_click(multipack_set_options)
                    self.logs.info("Multipack set type was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding multipack_set. Error: {e}")
                    raise

        # Nested class to handle entering a Discount value
        class Discount(baseclass):
            # Constructor: initializes driver and logger
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            # XPath for discount input field
            select_discount = "//div[@id='Discount ']//child::input"

            # Wait until discount input field is visible
            def click_discount(self):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_discount)

            # Main method to set discount value
            def discount(self, discount):
                try:
                    text_area = self.click_discount()  # Focus on the discount input
                    text_area.send_keys(Keys.CONTROL + "a")  # Select existing text
                    text_area.send_keys(Keys.DELETE)        # Clear field
                    text_area.send_keys(discount)           # Enter new value
                    self.logs.info("Discount was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding discount. Error: {e}")
                    raise

        # Nested class to handle editing all optional attributes in Single Viewer
        class Edit_Optional_Attributes(baseclass):

            # Constructor: initializes driver, logger, and attribute handler classes
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs
                self.edit = Edit_Single_View(driver)  # For opening edit mode
                self.bottom_closure = Single_Viewer.Optional_Attributes.Bottom_Closure(driver, logs)
                self.wash_care = Single_Viewer.Optional_Attributes.Wash_Care(driver, logs)
                self.sustainable = Single_Viewer.Optional_Attributes.Sustainable(driver, logs)
                self.character = Single_Viewer.Optional_Attributes.Character(driver, logs)
                self.multipack_set = Single_Viewer.Optional_Attributes.Multipack_Set(driver, logs)
                self.discount = Single_Viewer.Optional_Attributes.Discount(driver, logs)

            # Main method: edits all optional attributes with given values
            def edit_optional_attributes(self, bottom_closure_options, wash_care, sustainable, character, multipack_set_options, discount):
                self.bottom_closure.bottom_closure(bottom_closure_options)
                self.wash_care.wash_care(wash_care)
                self.sustainable.sustainable(sustainable)
                self.character.character(character)
                self.multipack_set.multipack_set(multipack_set_options)
                self.discount.discount(discount)

    class Images(baseclass):

        # Initialize logger with INFO level
        logs = utils.logger(loglevel=logging.INFO)

        # Constructor: accepts the Selenium WebDriver instance
        def __init__(self, driver):
            super().__init__(driver)  # Call baseclass constructor for utility methods
            self.driver = driver  # Store WebDriver instance for this class

        # XPath locator for the first product image in the draggable container
        select_product_images = "(//div[@class='horizontal-draggable-container']//child::div[@role = 'button'])[1]"

        # Wait until the product image element is clickable and return it
        def click_product_images(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.select_product_images)

        # Perform double-click on the product image to open/view it
        def images(self):
            actions = ActionChains(self.driver)
            actions.double_click(self.click_product_images()).perform()
            self.logs.info("Clicked on product images")

    class Image_Properties(baseclass):
        # Initialize logger with INFO level
        logs = utils.logger(loglevel=logging.INFO)

        # Constructor: accepts the Selenium WebDriver instance
        def __init__(self, driver):
            super().__init__(driver)  # Call to baseclass constructor for utility methods
            self.driver = driver  # Assign driver for local use in this class
            self.image_click = Image(driver)

        class Show_Original(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_show_original = "//span[@class = 'image-viewer-footer-text link enable-pointer active disable-html'][normalize-space() = 'Show Original']"

            def click_show_original(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_show_original)

        class Restore_Original(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs
            select_restore_original = "//span[@class = 'image-viewer-footer-text active link enable-pointer disable-html'][normalize-space() = 'Restore Original']"

            def click_restore_original(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_restore_original)

        class Edit_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_edit_image = "//div[contains(@class,'action-button enable-pointer active')][normalize-space() = 'Edit Image']"

            def click_edit_image(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_edit_image)

            def edit_image_click(self):
                self.click_edit_image().click()
                self.logs.info("Edit image button clicked")

        class Replace_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_upload_image = "//div[@class='image-carousal-content-upload enable-pointer']//img"

            def click_upload_image(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_upload_image)

        class Delete_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_delete_image = "//div[@class='delete-button enable-pointer ']"

            def click_delete_image(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_delete_image)

        class File_Name(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_file_name_edit = "(//div[@class = 'property']//child::div[contains(@class, 'ant-image')])[1]"

            def click_file_name_edit(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_file_name_edit)

        class Image_Group(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_file_image_edit = "(//div[@class = 'property']//child::div[contains(@class, 'ant-image')])[2]"

            def click_file_image_edit(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_file_image_edit)

        class Goto_Next_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_next_image = "//span[normalize-space()='chevron_right']"

            def click_next_image(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_next_image)

        class Goto_Previous_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_previous_image = "//span[normalize-space()='chevron_left']"

            def click_previous_image(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_previous_image)

        class Cancel_Image_Edit(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_cancel_button = "//img[@alt='close icon']"

            def click_cancel_button(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_cancel_button)

        class Save_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_save_button = "//button[@id='save-button']"

            def click_save_button(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.select_save_button)