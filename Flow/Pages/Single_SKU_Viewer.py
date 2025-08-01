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

    select_single_view = "//button[2]"
    select_list_view = "//button[1]"
    select_enter_attribute_name = "//input[@placeholder='Enter attribute name']"
    select_details_button = "//span[@class='ao-sub-heading']"
    select_information = "//div[contains(@class,'ant-tabs-content-holder')]//button[1]"
    select_knowledgebase = "//div[contains(@class,'ant-tabs-content-holder')]//button[1]"
    select_previous_page = ".iconify.iconify--weui.disable-html" #CSS Selector
    select_next_page = "(//*[name()='svg'][@role='img'])[84]"


    def wait_single_view(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_single_view)

    def get_single_view(self):
        return self.driver.find_element(By.XPATH, self.select_single_view)


    def click_single_view(self):
        try:
            self.wait_single_view()  # Ensure the element is ready for interaction
            self.get_single_view().click()  # Perform the click operation
            self.logs.info("Clicked on Single View")  # Log the action
        except Exception as e:
            self.logs.error(f"Error occurred while clicking on Single View button. Error: {e}")
            raise

# Class to handle actions related to the Grid View selection in the UI
class Edit_Single_View(baseclass):
    # Initialize logger with INFO level for capturing execution details
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Initialize baseclass for utility methods
        self.driver = driver  # Store the driver instance for use within this class
        self.help = SKU_Viewer(driver)

    # XPath locator for the Grid View button
    edit = "//span[normalize-space() = 'Edit']"

    # Waits until the Grid View button is clickable
    def wait_edit(self):
        self.wait_for_clickability_of_element(By.XPATH, self.edit)

    # Returns the WebElement of the Grid View button
    def get_edit(self):
        return self.driver.find_element(By.XPATH, self.edit)

    def click_edit(self):
        try:
            self.wait_edit()
            self.get_edit().click()
            self.logs.info("Clicked on Edit View")
        except Exception as e:
            self.logs.error(f"Error occurred while clicking on Edit View. Error: {e}")
            raise

    def edit_single_view(self):
        try:
            self.help.click_single_view()
            self.click_edit()
            self.logs.info("We are in the edit screen of sku grid view page")
        except Exception as e:
            self.logs.error(f"Error occurred while clicking on SKU Grid View. Error: {e}")
            raise

class Single_Viewer(baseclass):

    class Mandatory_Attributes(baseclass):

        # Initialize logger with INFO level
        logs = utils.logger(loglevel=logging.INFO)

        # Constructor: accepts the Selenium WebDriver instance
        def __init__(self, driver):
            super().__init__(driver)  # Call to baseclass constructor for utility methods
            self.driver = driver  # Assign driver for local use in this class

        class Description(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_description = "//div[@id='Description']//child::textarea"

            def wait_description(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_description)

            def get_description(self):
                return self.driver.find_element(By.XPATH, self.select_description)

            def description(self, description):
                try:
                    self.wait_description()
                    text_area = self.get_description()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(description)
                    self.logs.info("Description was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding description. Error: {e}")
                    raise

        class Style_Note(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_style_note = "//div[@id='styleNote']//child::textarea"

            def wait_styleNote(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_style_note)

            def get_style_note(self):
                return self.driver.find_element(By.XPATH, self.select_style_note)

            def style_note(self, style_note):
                try:
                    self.wait_styleNote()
                    text_area = self.get_style_note()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(style_note)
                    self.logs.info("Style Note was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding style note. Error: {e}")

        class Material_And_Core(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_material_and_core = "//div[@id='materialAndCare']//child::textarea"

            def wait_material_and_core(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_material_and_core)

            def get_material_and_core(self):
                return self.driver.find_element(By.XPATH, self.select_material_and_core)

            def material_and_core(self, material_and_core):
                try:
                    self.wait_material_and_core()
                    text_area = self.get_material_and_core()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(material_and_core)
                    self.logs.info("Material and Core was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding material and core. Error: {e}")
                    raise

        class Size_And_Fit(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_size_and_fit = "//div[@id='sizeAndFit']//child::textarea"

            def wait_size_and_fit(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_size_and_fit)

            def get_size_and_fit(self):
                return self.driver.find_element(By.XPATH, self.select_size_and_fit)

            def size_and_fit(self, size_and_fit):
                try:
                    self.wait_size_and_fit()
                    text_area = self.get_size_and_fit()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(size_and_fit)
                    self.logs.info("Size and Fit was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding size and fit. Error: {e}")
                    raise

        class Product_Display_Name(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_product_display_name = "//div[@id='productDisplayName']//child::textarea"

            def wait_product_display_name(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_product_display_name)

            def get_product_display_name(self):
                return self.driver.find_element(By.XPATH, self.select_product_display_name)

            def product_display_name(self, product_display_name):
                try:
                    self.wait_product_display_name()
                    text_area = self.get_product_display_name()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(product_display_name)
                    self.logs.info("Product Display Name was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding product display name. Error: {e}")
                    raise

        class List_View_Name(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_list_view_name = "//div[@id='listViewName']//child::textarea"

            def wait_list_view_name(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_list_view_name)

            def get_list_view_name(self):
                return self.driver.find_element(By.XPATH, self.select_list_view_name)

            def list_view_name(self, list_view_name):
                try:
                    self.wait_list_view_name()
                    text_area = self.get_list_view_name()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(list_view_name)
                    self.logs.info("List View Name was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding list view name. Error: {e}")

        class Comments(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_comments = "//div[@id='comments']//child::textarea"

            def wait_comments(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_comments)

            def get_comments(self):
                return self.driver.find_element(By.XPATH, self.select_comments)

            def comments(self, comments):
                try:
                    self.wait_comments()
                    text_area = self.get_comments()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(comments)
                    self.logs.info("Comments was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding comments. Error: {e}")
                    raise

        class Product_Name(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_product_name = "//div[@id='productName']//child::textarea"

            def wait_product_name(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_product_name)

            def get_product_name(self):
                return self.driver.find_element(By.XPATH, self.select_product_name)

            def product_name(self, product_name):
                try:
                    self.wait_product_name()
                    text_area = self.get_product_name()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(product_name)
                    self.logs.info("Product Name was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding product name. Error: {e}")

        class Occasion(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_occasion = "//div[@id='Occasion']//span[@class='ant-select-selection-wrap']"
            select_occasion_type = "//div[contains(text(),'{}')]"

            def wait_occasion(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_occasion)

            def wait_occasion_type(self, occasion_type):
                self.wait_for_clickability_of_element(By.XPATH, self.select_occasion_type.format(occasion_type))

            def get_occasion(self):
                return self.driver.find_element(By.XPATH, self.select_occasion)

            def get_occasion_type(self, occasion_type):
                return self.driver.find_element(By.XPATH, self.select_occasion_type.format(occasion_type))

            def click_occasion(self):
                self.wait_occasion()
                self.get_occasion().click()
                self.logs.info("Occasion dropdown clicked")

            def click_occasion_type(self, occasion_type):
                self.wait_occasion_type(occasion_type)
                self.get_occasion_type(occasion_type).click()
                self.logs.info("Occasion type selected")

            def occasion(self, occasion_type):
                try:
                    self.click_occasion()
                    self.click_occasion_type(occasion_type)
                    self.logs.info("Occasion was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding occasion. Error: {e}")
                    raise

        class Sleeve_Length(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_sleeve_length = "//div[@id='Sleeve Length']//span[@class='ant-select-selection-wrap']"
            select_sleeve_length_type = "//div[contains(text(),'{}')]"

            def wait_sleeve_length(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_sleeve_length)

            def wait_sleeve_length_type(self, sleeve_length_type):
                self.wait_for_clickability_of_element(By.XPATH, self.select_sleeve_length_type.format(sleeve_length_type))

            def get_sleeve_length(self):
                return self.driver.find_element(By.XPATH, self.select_sleeve_length)

            def get_sleeve_length_type(self, sleeve_length_type):
                return self.driver.find_element(By.XPATH, self.select_sleeve_length_type.format(sleeve_length_type))

            def click_sleeve_length(self):
                self.wait_sleeve_length()
                self.get_sleeve_length().click()
                self.logs.info("Sleeve length button clicked")

            def click_sleeve_length_type(self, sleeve_length_type):
                self.wait_sleeve_length_type(sleeve_length_type)
                self.get_sleeve_length_type(sleeve_length_type).click()
                self.logs.info("Sleeve length type selected")

            def sleeve_length(self, sleeve_length_type):
                try:
                    self.click_sleeve_length()
                    self.click_sleeve_length_type(sleeve_length_type)
                    self.logs.info("Sleeve length was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding sleeve. Error: {e}")

        class Neck(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_neck = "//div[@id='Neck']//span[@class='ant-select-selection-wrap']"
            select_neck_type = "//div[contains(text(),'{}')]"

            def wait_neck(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_neck)

            def wait_neck_type(self, neck_type):
                self.wait_for_clickability_of_element(By.XPATH, self.select_neck_type.format(neck_type))

            def get_neck(self):
                return self.driver.find_element(By.XPATH, self.select_neck)

            def get_neck_type(self, neck_type):
                return self.driver.find_element(By.XPATH, self.select_neck_type.format(neck_type))

            def click_neck(self):
                self.wait_neck()
                self.get_neck().click()
                self.logs.info("Neck button clicked")

            def click_neck_type(self, neck_type):
                self.wait_neck_type(neck_type)
                self.get_neck_type(neck_type).click()
                self.logs.info("Neck type selected")

            def neck(self, neck_type):
                try:
                    self.click_neck()
                    self.click_neck_type(neck_type)
                    self.logs.info("Neck was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding neck. Error: {e}")
                    raise

        class Add_Ons(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_add_ons = "//div[@id='Add-Ons']//span[@class='ant-select-selection-wrap']"
            select_add_ons_type = "//div[contains(text(),'{}')]"

            def wait_add_ons(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_add_ons)

            def wait_add_ons_type(self, add_ons_type):
                self.wait_for_clickability_of_element(By.XPATH, self.select_add_ons_type.format(add_ons_type))

            def get_add_ons(self):
                return self.driver.find_element(By.XPATH, self.select_add_ons)

            def get_add_ons_type(self, add_ons_type):
                return self.driver.find_element(By.XPATH, self.select_add_ons_type.format(add_ons_type))

            def click_add_ons(self):
                self.wait_add_ons()
                self.get_add_ons().click()
                self.logs.info("Add Ons button clicked")

            def click_add_ons_type(self, add_ons_type):
                self.wait_add_ons_type(add_ons_type)
                self.get_add_ons_type(add_ons_type).click()
                self.logs.info("Add Ons type selected")

            def add_ons(self, add_ons_type):
                try:
                    self.click_add_ons()
                    self.click_add_ons_type(add_ons_type)
                    self.logs.info("Adding Ons was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding ons. Error: {e}")

        class Top_Fabric(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_top_fabric = "//div[@id='Top Fabric']//div[@class='ant-select-selector']"
            select_top_fabric_type = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[1]"

            def wait_top_fabric(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_top_fabric)

            def wait_top_fabric_type(self, top_fabric_type):
                self.wait_for_clickability_of_element(By.XPATH, self.select_top_fabric_type.format(top_fabric_type))

            def get_top_fabric(self):
                return self.driver.find_element(By.XPATH, self.select_top_fabric)

            def get_top_fabric_type(self, top_fabric_type):
                return self.driver.find_element(By.XPATH, self.select_top_fabric_type.format(top_fabric_type))

            def click_top_fabric(self):
                self.wait_top_fabric()
                self.get_top_fabric().click()
                self.logs.info("Top Fabric dropdown clicked")

            def click_top_fabric_type(self, top_fabric_type):
                self.wait_top_fabric_type(top_fabric_type)
                element = self.get_top_fabric_type(top_fabric_type)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Top Fabric type selected")

            def top_fabric(self, top_fabric_type):
                try:
                    self.click_top_fabric()
                    self.click_top_fabric_type(top_fabric_type)
                    self.logs.info("Top Fabric was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding top fabric. Error: {e}")
                    raise

        class Bottom_Fabric(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_bottom_fabric = "//div[@id='Bottom Fabric']//div[@class='ant-select-selector']"
            select_bottom_fabric_type = "(//div[@class='ant-select-item-option-content'][normalize-space()='{}'])[2]"

            def wait_bottom_fabric(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_fabric)

            def wait_bottom_fabric_type(self, bottom_fabric_type):
                self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_fabric_type.format(bottom_fabric_type))

            def get_bottom_fabric(self):
                return self.driver.find_element(By.XPATH, self.select_bottom_fabric)

            def get_bottom_fabric_type(self, bottom_fabric_type):
                return self.driver.find_element(By.XPATH, self.select_bottom_fabric_type.format(bottom_fabric_type))

            def click_bottom_fabric(self):
                self.wait_bottom_fabric()
                self.get_bottom_fabric().click()
                self.logs.info("Bottom Fabric button clicked")

            def click_bottom_fabric_type(self, bottom_fabric_type):
                self.wait_bottom_fabric_type(bottom_fabric_type)
                element = self.get_bottom_fabric_type(bottom_fabric_type)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Bottom Fabric type selected")

            def bottom_fabric(self, bottom_fabric_type):
                try:
                    self.click_bottom_fabric()
                    self.click_bottom_fabric_type(bottom_fabric_type)
                    self.logs.info("Bottom fabric was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding bottom fabric. Error: {e}")
                    raise

        class Bottom_Type(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_bottom_type = "//div[@id='Bottom Type']//div[@class='ant-select-selector']"
            select_bottom_type_options = "//div[contains(text(),'{}')]"

            def wait_bottom_type(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_type)

            def wait_bottom_type_options(self, bottom_type_options):
                self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_type_options.format(bottom_type_options))

            def get_bottom_type(self):
                return self.driver.find_element(By.XPATH, self.select_bottom_type)

            def get_bottom_type_options(self, bottom_type_options):
                return self.driver.find_element(By.XPATH, self.select_bottom_type_options.format(bottom_type_options))

            def click_bottom_type(self):
                self.wait_bottom_type()
                self.get_bottom_type().click()
                self.logs.info("Bottom Type button clicked")

            def click_bottom_type_options(self, bottom_type_options):
                self.wait_bottom_type_options(bottom_type_options)
                element = self.get_bottom_type_options(bottom_type_options)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Bottom Type options selected")

            def bottom_type(self, bottom_type_options):
                try:
                    self.click_bottom_type()
                    self.click_bottom_type_options(bottom_type_options)
                    self.logs.info("Bottom Type options was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding bottom type. Error: {e}")

        class Top_Type(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs


            select_top_type = "//div[@id='Top Type']//div[@class='ant-select-selector']"
            select_top_type_options = "//div[contains(text(),'{}')]"

            def wait_top_type(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_top_type)

            def wait_top_type_options(self, top_type_options):
                self.wait_for_clickability_of_element(By.XPATH, self.select_top_type_options.format(top_type_options))

            def get_top_type(self):
                return self.driver.find_element(By.XPATH, self.select_top_type)

            def get_top_type_options(self, top_type_options):
                return self.driver.find_element(By.XPATH, self.select_top_type_options.format(top_type_options))

            def click_top_type(self):
                self.wait_top_type()
                self.get_top_type().click()
                self.logs.info("Top Type button clicked")

            def click_top_type_options(self, top_type_options):
                self.wait_top_type_options(top_type_options)
                element = self.get_top_type_options(top_type_options)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Top Type options selected")

            def top_type(self, top_type_options):
                try:
                    self.wait_top_type()
                    self.get_top_type().click()
                    self.wait_top_type_options(top_type_options)
                    self.get_top_type_options(top_type_options).click()
                except Exception as e:
                    self.logs.error(f"Error occurred while adding top type. Error: {e}")
                    raise

        class Bottom_Pattern(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_bottom_pattern = "//div[@id='Bottom Pattern']//div[@class='ant-select-selector']"
            select_bottom_pattern_options = "(//div[contains(text(),'{}')])[1]"

            def wait_bottom_pattern(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_pattern)

            def get_bottom_pattern(self):
                return self.driver.find_element(By.XPATH, self.select_bottom_pattern)

            def wait_bottom_pattern_options(self, bottom_pattern_options):
                self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_pattern_options.format(bottom_pattern_options))

            def get_bottom_pattern_options(self, bottom_pattern_options):
                return self.driver.find_element(By.XPATH, self.select_bottom_pattern_options.format(bottom_pattern_options))

            def click_bottom_pattern(self):
                self.wait_bottom_pattern()
                self.get_bottom_pattern().click()
                self.logs.info("Bottom Pattern button clicked")

            def click_bottom_pattern_options(self, bottom_pattern_options):
                self.wait_bottom_pattern_options(bottom_pattern_options)
                element = self.get_bottom_pattern_options(bottom_pattern_options)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Bottom Pattern options selected")

            def bottom_pattern(self, bottom_pattern_options):
                try:
                    self.click_bottom_pattern()
                    self.click_bottom_pattern_options(bottom_pattern_options)
                    self.logs.info("Bottom Pattern options was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding bottom pattern. Error: {e}")
                    raise

        class Top_Pattern(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_top_pattern = "//div[@id='Top Pattern']//div[@class='ant-select-selector']"
            select_top_pattern_options = "(//div[contains(text(),'{}')])[2]"

            def wait_top_pattern(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_top_pattern)

            def wait_top_pattern_options(self, top_pattern_options):
                self.wait_for_clickability_of_element(By.XPATH, self.select_top_pattern_options.format(top_pattern_options))

            def get_top_pattern(self):
                return self.driver.find_element(By.XPATH, self.select_top_pattern)

            def get_top_pattern_options(self, top_pattern_options):
                return self.driver.find_element(By.XPATH, self.select_top_pattern_options.format(top_pattern_options))

            def click_top_pattern(self):
                self.wait_top_pattern()
                self.get_top_pattern().click()
                self.logs.info("Top Pattern button clicked")

            def click_top_pattern_options(self, top_pattern_options):
                self.wait_top_pattern_options(top_pattern_options)
                element = self.get_top_pattern_options(top_pattern_options)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Top Pattern options selected")

            def top_pattern(self, top_pattern_options):
                try:
                    self.click_top_pattern()
                    self.click_top_pattern_options(top_pattern_options)
                    self.logs.info("Top Pattern options was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding top pattern. Error: {e}")
                    raise

        class Body_Or_Garment_Size(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_body_or_garment_size = "//div[@id='Body or Garment Size']//child::textarea"

            def wait_body_or_garment_size(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_body_or_garment_size)

            def get_body_or_garment_size(self):
                return self.driver.find_element(By.XPATH, self.select_body_or_garment_size)

            def body_or_garment_size(self, body_or_garment_size):
                try:
                    self.wait_body_or_garment_size()
                    text_area = self.get_body_or_garment_size()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(body_or_garment_size)
                    self.logs.info("Body or Garment size was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding body or garment size. Error: {e}")
                    raise

        class Brand_Name(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_brand_name = "//div[@id='brandName']//child::textarea"

            def wait_brand_name(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_brand_name)

            def get_brand_name(self):
                return self.driver.find_element(By.XPATH, self.select_brand_name)

            def brand_name(self, brand_name):
                try:
                    self.wait_brand_name()
                    text_area = self.get_brand_name()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(brand_name)
                    self.logs.info("Brand name was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding brand name. Error: {e}")
                    raise

        class Gender(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_gender = "//div[@id='gender']//child::textarea"

            def wait_gender(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_gender)

            def get_gender(self):
                return self.driver.find_element(By.XPATH, self.select_gender)

            def gender(self, gender):
                try:
                    self.wait_gender()
                    text_area = self.get_gender()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(gender)
                    self.logs.info("Gender was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding gender. Error: {e}")
                    raise

        class Usage(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_usage = "//div[@id='usage']//child::textarea"

            def wait_usage(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_usage)

            def get_usage(self):
                return self.driver.find_element(By.XPATH, self.select_usage)

            def usage(self, usage):
                try:
                    self.wait_usage()
                    text_area = self.get_usage()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(usage)
                    self.logs.info("Usage was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding usage. Error: {e}")
                    raise

        class Quantity(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_quantity = "//div[@id='Quantity ']//child::input"

            def wait_quantity(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_quantity)

            def get_quantity(self):
                return self.driver.find_element(By.XPATH, self.select_quantity)

            def quantity(self, quantity):
                try:
                    self.wait_quantity()
                    text_area = self.get_quantity()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(quantity)
                    self.logs.info("Quantity was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding quantity. Error: {e}")
                    raise

        class Price(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_price = "//div[@id='Price ']//child::input"

            def wait_price(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_price)

            def get_price(self):
                return self.driver.find_element(By.XPATH, self.select_price)

            def price(self, price):
                try:
                    self.wait_price()
                    text_area = self.get_price()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(price)
                    self.logs.info("Price was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding price. Error: {e}")
                    raise

        class Edit_Mandatory_Attributes(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs
                self.edit = Edit_Single_View(driver)

                mandatory_attributes = [ "description", "style_note", "material_and_core", "size_and_fit", "product_display_name", "list_view_name", "comments",
                                    "product_name", "occasion", "sleeve_length", "neck", "add_ons", "top_fabric", "bottom_fabric", "bottom_type", "top_type",
                                    "bottom_pattern", "top_pattern", "body_or_garment_size", "brand_name", "gender", "usage", "quantity", "price" ]
                for attribute in mandatory_attributes:
                    words = attribute.split("_")  # Step 1: Split the attribute by underscore
                    capitalized_words = []  # Step 2: Initialize a list

                    for word in words:
                        capitalized_words.append(word.capitalize())  # Step 3: Capitalize each word

                    class_name = "_".join(capitalized_words)  # Step 4: Join them into a PascalCase name
                    class_ref = getattr(Single_Viewer.Mandatory_Attributes, class_name)
                    setattr(self, attribute, class_ref(driver, logs))

            def edit_mandatory_attributes(self, description, style_note, material_and_core, size_and_fit, product_display_name, list_view_name, comments,
                                          product_name, occasion_type, sleeve_length_type, neck_type, add_ons_type, top_fabric_type, bottom_fabric_type,
                                          bottom_type_options, top_type_options, bottom_pattern_options, top_pattern_options, body_or_garment_size, brand_name,
                                          gender, usage, quantity, price):
                self.edit.edit_single_view()
                self.description.description(description)
                self.style_note.style_note(style_note)
                self.material_and_core.material_and_core(material_and_core)
                self.size_and_fit.size_and_fit(size_and_fit)
                self.product_display_name.product_display_name(product_display_name)
                self.list_view_name.list_view_name(list_view_name)
                self.comments.comments(comments)
                self.product_name.product_name(product_name)
                time.sleep(2)
                self.occasion.occasion(occasion_type)
                time.sleep(2)
                self.sleeve_length.sleeve_length(sleeve_length_type)
                time.sleep(2)
                self.neck.neck(neck_type)
                time.sleep(2)
                self.add_ons.add_ons(add_ons_type)
                time.sleep(2)
                self.top_fabric.top_fabric(top_fabric_type)
                time.sleep(2)
                self.bottom_fabric.bottom_fabric(bottom_fabric_type)
                time.sleep(2)
                self.bottom_type.bottom_type(bottom_type_options)
                time.sleep(2)
                self.top_type.top_type(top_type_options)
                time.sleep(2)
                self.bottom_pattern.bottom_pattern(bottom_pattern_options)
                time.sleep(2)
                self.top_pattern.top_pattern(top_pattern_options)
                time.sleep(2)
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

        class Bottom_Closure(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_bottom_closure = "//div[@id='Bottom Closure']//div[@class='ant-select-selector']"
            select_bottom_closure_type = "//div[contains(text(),'{}')]"

            def wait_bottom_closure(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_closure)

            def get_bottom_closure(self):
                return self.driver.find_element(By.XPATH, self.select_bottom_closure)

            def wait_bottom_closure_type(self, bottom_closure_options):
                self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_closure_type.format(bottom_closure_options))

            def get_bottom_closure_type(self, bottom_closure_options):
                return self.driver.find_element(By.XPATH, self.select_bottom_closure_type.format(bottom_closure_options))

            def click_bottom_closure(self):
                self.wait_bottom_closure()
                self.get_bottom_closure().click()
                self.logs.info("Bottom closure button clicked")

            def click_bottom_closure_type(self, bottom_closure_options):
                self.wait_bottom_closure_type(bottom_closure_options)
                element = self.get_bottom_closure_type(bottom_closure_options)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Bottom closure type selected")

            def bottom_closure(self, bottom_closure_options):
                try:
                    self.click_bottom_closure()
                    self.click_bottom_closure_type(bottom_closure_options)
                    self.logs.info("Bottom closure was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding bottom_closure. Error: {e}")
                    raise

        class Wash_Care(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_wash_care = "//div[@id='Wash Care']//child::textarea"

            def wait_wash_care(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_wash_care)

            def get_wash_care(self):
                return self.driver.find_element(By.XPATH, self.select_wash_care)

            def wash_care(self, wash_care):
                try:
                    self.wait_wash_care()
                    text_area = self.get_wash_care()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(wash_care)
                    self.logs.info("Wash care was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding wash_care. Error: {e}")
                    raise

        class Sustainable(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_sustainable = "//div[@id='Sustainable']//child::textarea"

            def wait_sustainable(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_sustainable)

            def get_sustainable(self):
                return self.driver.find_element(By.XPATH, self.select_sustainable)

            def click_sustainable(self, sustainable):
                try:
                    self.wait_sustainable()
                    text_area = self.get_sustainable()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(sustainable)
                    self.logs.info("Sustainable was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding sustainable. Error: {e}")
                    raise

        class Character(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_character_field = "//div[@id='Character']//div[@class='ant-select-selector']"
            select_character = "//div[@class='ant-select-item-option-content'][normalize-space()='{}']"

            def wait_character_field(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_character_field)

            def wait_character_type(self, character):
                self.wait_for_clickability_of_element(By.XPATH, self.select_character.format(character))

            def get_character_field(self):
                return self.driver.find_element(By.XPATH, self.select_character_field)

            def get_character_type(self, character):
                return self.driver.find_element(By.XPATH, self.select_character.format(character))

            def click_character_field(self):
                self.wait_character_field()
                self.get_character_field().click()
                self.logs.info("Character button was clicked")

            def click_character_type(self, character):
                self.wait_character_type(character)
                element = self.get_character_type(character)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Character type was selected")

            def character(self, character):
                try:
                    self.click_character_field()
                    self.click_character_type(character)
                    self.logs.info("Character type was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding character. Error: {e}")
                    raise


        class Multipack_Set(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_multipack_set = "//div[@id='Multipack Set']//div[@class='ant-select-selector']"
            select_multipack_set_type = "//div[@title='{}']"

            def wait_multipack_set(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_multipack_set)

            def wait_multipack_set_type(self, multipack_set_options):
                self.wait_for_clickability_of_element(By.XPATH, self.select_multipack_set_type.format(multipack_set_options))

            def get_multipack_set(self):
                return self.driver.find_element(By.XPATH, self.select_multipack_set)

            def get_multipack_set_type(self, multipack_set_options):
                return self.driver.find_element(By.XPATH, self.select_multipack_set_type.format(multipack_set_options))

            def click_multipack_set(self):
                self.wait_multipack_set()
                self.get_multipack_set().click()
                self.logs.info("Multipack set button clicked")

            def click_multipack_set_type(self, multipack_set_options):
                self.wait_multipack_set_type(multipack_set_options)
                element = self.get_multipack_set_type(multipack_set_options)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                self.driver.execute_script("arguments[0].click();", element)
                self.logs.info("Multipack set type was selected")

            def multipack_set(self, multipack_set_options):
                try:
                    self.click_multipack_set()
                    self.click_multipack_set_type(multipack_set_options)
                    self.logs.info("Multipack set type was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding multipack_set. Error: {e}")
                    raise

        class Discount(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_discount = "//div[@id='Discount ']//child::input"

            def wait_discount(self):
                self.wait_for_visibility_of_element(By.XPATH, self.select_discount)

            def get_discount(self):
                return self.driver.find_element(By.XPATH, self.select_discount)

            def discount(self, discount):
                try:
                    self.wait_discount()
                    text_area = self.get_discount()
                    text_area.send_keys(Keys.CONTROL + "a")
                    text_area.send_keys(Keys.DELETE)
                    text_area.send_keys(discount)
                    self.logs.info("Discount was added successfully")
                except Exception as e:
                    self.logs.error(f"Error occurred while adding discount. Error: {e}")
                    raise

        class Edit_Optional_Attributes(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs
                self.edit = Edit_Single_View(driver)
                self.bottom_closure = Single_Viewer.Optional_Attributes.Bottom_Closure(driver, logs)
                self.wash_care = Single_Viewer.Optional_Attributes.Wash_Care(driver, logs)
                self.sustainable = Single_Viewer.Optional_Attributes.Sustainable(driver, logs)
                self.character = Single_Viewer.Optional_Attributes.Character(driver, logs)
                self.multipack_set = Single_Viewer.Optional_Attributes.Multipack_Set(driver, logs)
                self.discount = Single_Viewer.Optional_Attributes.Discount(driver, logs)

            def edit_optional_attributes(self, bottom_closure_options, wash_care, sustainable, character, multipack_set_options, discount):
                self.edit.edit_single_view()
                time.sleep(2)
                self.bottom_closure.bottom_closure(bottom_closure_options)
                time.sleep(2)
                self.wash_care.wash_care(wash_care)
                time.sleep(2)
                self.sustainable.click_sustainable(sustainable)
                time.sleep(2)
                self.character.character(character)
                time.sleep(2)
                self.multipack_set.multipack_set(multipack_set_options)
                time.sleep(2)
                self.discount.discount(discount)
                time.sleep(2)

    class Images(baseclass):

        # Initialize logger with INFO level
        logs = utils.logger(loglevel=logging.INFO)

        # Constructor: accepts the Selenium WebDriver instance
        def __init__(self, driver):
            super().__init__(driver)  # Call to baseclass constructor for utility methods
            self.driver = driver  # Assign driver for local use in this class

        select_product_images = "(//div[@class='horizontal-draggable-container']//child::div[@role = 'button'])[1]"

        def wait_product_images(self):
            self.wait_for_clickability_of_element(By.XPATH, self.select_product_images)

        def get_product_images(self):
            return self.driver.find_elements(By.XPATH, self.select_product_images)

        def images(self):
            self.wait_product_images()
            actions = ActionChains(self.driver)
            actions.double_click(self.get_product_images()).perform()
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

            def wait_show_original(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_show_original)

            def get_show_original(self):
                return self.driver.find_element(By.XPATH, self.select_show_original)



        class Restore_Original(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs
            select_restore_original = "//span[@class = 'image-viewer-footer-text active link enable-pointer disable-html'][normalize-space() = 'Restore Original']"

            def wait_restore_original(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_restore_original)

            def get_restore_original(self):
                return self.driver.find_element(By.XPATH, self.select_restore_original)

        class Edit_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_edit_image = "//div[contains(@class,'action-button enable-pointer active')][normalize-space() = 'Edit Image']"

            def wait_edit_image(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_edit_image)

            def get_edit_image(self):
                return self.driver.find_element(By.XPATH, self.select_edit_image)

            def click_edit_image(self):
                self.wait_edit_image()
                self.get_edit_image().click()
                self.logs.info("Edit image button clicked")

        class Replace_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_upload_image = "//div[@class='image-carousal-content-upload enable-pointer']//img"

            def wait_upload_image(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_upload_image)

            def get_upload_image(self):
                return self.driver.find_element(By.XPATH, self.select_upload_image)



        class Delete_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_delete_image = "//div[@class='delete-button enable-pointer ']"

            def wait_delete_image(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_delete_image)

            def get_delete_image(self):
                return self.driver.find_element(By.XPATH, self.select_delete_image)



        class File_Name(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_file_name_edit = "(//div[@class = 'property']//child::div[contains(@class, 'ant-image')])[1]"

            def wait_file_name_edit(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_file_name_edit)

            def get_file_name_edit(self):
                return self.driver.find_element(By.XPATH, self.select_file_name_edit)



        class Image_Group(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_file_image_edit = "(//div[@class = 'property']//child::div[contains(@class, 'ant-image')])[2]"

            def wait_file_image_edit(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_file_image_edit)

            def get_file_image_edit(self):
                return self.driver.find_element(By.XPATH, self.select_file_image_edit)




        class Goto_Next_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_next_image = "//span[normalize-space()='chevron_right']"

            def wait_next_image(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_next_image)

            def get_next_image(self):
                return self.driver.find_element(By.XPATH, self.select_next_image)



        class Goto_Previous_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_previous_image = "//span[normalize-space()='chevron_left']"

            def wait_previous_image(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_previous_image)

            def get_previous_image(self):
                return self.driver.find_element(By.XPATH, self.select_previous_image)

        class Cancel_Image_Edit(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_cancel_button = "//img[@alt='close icon']"

            def wait_cancel_button(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_cancel_button)

            def get_cancel_button(self):
                return self.driver.find_element(By.XPATH, self.select_cancel_button)

        class Save_Image(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_save_button = "//button[@id='save-button']"

            def wait_save_button(self):
                self.wait_for_clickability_of_element(By.XPATH, self.select_save_button)

            def get_save_button(self):
                return self.driver.find_element(By.XPATH, self.select_save_button)