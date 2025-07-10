import logging
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils
from selenium.webdriver.common.by import By


# Class to handle actions related to the Grid View selection in the UI
class Edit_Grid_View(baseclass):
    # Initialize logger with INFO level for capturing execution details
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Initialize baseclass for utility methods
        self.driver = driver  # Store the driver instance for use within this class

    # XPath locator for the Grid View button
    grid_view = "//button[2]"
    edit = "//span[normalize-space() = 'Edit']"

    # Waits until the Grid View button is clickable
    def wait_grid_view(self):
        self.wait_for_clickability_of_element(By.XPATH, self.grid_view)

    def wait_edit(self):
        self.wait_for_clickability_of_element(By.XPATH, self.edit)

    # Returns the WebElement of the Grid View button
    def get_grid_view(self):
        return self.driver.find_element(By.XPATH, self.grid_view)

    def get_edit(self):
        return self.driver.find_element(By.XPATH, self.edit)

    # Waits for the Grid View button to be clickable and then clicks it
    def click_grid_view(self):
        try:
            self.wait_grid_view()  # Ensure the element is ready for interaction
            self.get_grid_view().click()  # Perform the click operation
            self.logs.info("Clicked on Grid View")  # Log the action
        except Exception as e:
            self.logs.error(f"Error occurred while clicking on Grid View button. Error: {e}")
            raise

    def click_edit(self):
        try:
            self.wait_edit()
            self.get_edit().click()
            self.logs.info("Clicked on Edit View")
        except Exception as e:
            self.logs.error(f"Error occurred while clicking on Edit View. Error: {e}")
            raise

    def sku_grid_view(self):
        try:
            self.click_grid_view()
            self.click_edit()
            self.logs.info("We are in the edit screen of sku grid view page")
        except Exception as e:
            self.logs.error(f"Error occurred while clicking on SKU Grid View. Error: {e}")
            raise

class Mandatory_Attributes(baseclass):

    # Initialize logger with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class

    select_description = "//div[@id='Description']"
    select_style_note = "//div[@id='styleNote']"
    select_material_and_core = "//div[@id='materialAndCare']"
    select_size_and_fit = "//div[@id='sizeAndFit']"
    select_product_display_name = "//div[@id='productDisplayName']"
    select_list_view_name = "//div[@id='listViewName']"
    select_comments = "//div[@id='comments']"
    select_product_name = "//div[@id='productName']"
    select_occasion = "//div[@id='Occasion']"
    select_sleeve_length = "//div[@id='Occasion']"
    select_neck = "//div[@id='Occasion']"
    select_add_ons = "//div[@id='Occasion']"
    select_top_fabric = "//div[@id='Top Fabric']"
    select_bottom_fabric = "//div[@id='Bottom Fabric']"
    select_bottom_type = "//div[@id='Bottom Type']"
    select_top_type = "//div[@id='Top Type']"
    select_bottom_pattern = "//div[@id='Bottom Pattern']"
    select_top_pattern = "//div[@id='Top Pattern']"
    select_body_or_garment_size = "//div[@id='Body or Garment Size']"
    select_brand_name = "//div[@id='brandName']"
    select_gender = "//div[@id='gender']"
    select_usage = "//div[@id='usage']"
    select_quantity = "//div[@id='Quantity ']"
    select_price = "//div[@id='Price ']"

    def wait_description(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_description)

    def wait_styleNote(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_style_note)

    def wait_material_and_core(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_material_and_core)

    def wait_list_view_name(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_list_view_name)

    def wait_size_and_fit(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_size_and_fit)

    def wait_product_display_name(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_product_display_name)

    def wait_list_view(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_list_view_name)

    def wait_comments(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_comments)

    def wait_product_name(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_product_name)

    def wait_occasion(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_occasion)

    def wait_sleeve_length(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_sleeve_length)

    def wait_neck(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_neck)

    def wait_add_ons(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_add_ons)

    def wait_top_fabric(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_top_fabric)

    def wait_bottom_fabric(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_fabric)

    def wait_bottom_type(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_type)

    def wait_top_type(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_top_type)

    def wait_bottom_pattern(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_pattern)

    def wait_top_pattern(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_top_pattern)

    def wait_body_or_garment_size(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_body_or_garment_size)

    def wait_brand_name(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_brand_name)

    def wait_gender(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_gender)

    def wait_usage(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_usage)

    def wait_quantity(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_quantity)

    def wait_price(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_price)

    def get_description(self):
        return self.driver.find_element(By.XPATH, self.select_description)

    def get_style_note(self):
        return self.driver.find_element(By.XPATH, self.select_style_note)

    def get_material_and_core(self):
        return self.driver.find_element(By.XPATH, self.select_material_and_core)

    def get_product_display_name(self):
        return self.driver.find_element(By.XPATH, self.select_product_display_name)

    def get_list_view_name(self):
        return self.driver.find_element(By.XPATH, self.select_list_view_name)

    def get_comments(self):
        return self.driver.find_element(By.XPATH, self.select_comments)

    def get_product_name(self):
        return self.driver.find_element(By.XPATH, self.select_product_name)

    def get_occasion(self):
        return self.driver.find_element(By.XPATH, self.select_occasion)

    def get_sleeve_length(self):
        return self.driver.find_element(By.XPATH, self.select_sleeve_length)

    def get_neck(self):
        return self.driver.find_element(By.XPATH, self.select_neck)

    def get_add_ons(self):
        return self.driver.find_element(By.XPATH, self.select_add_ons)

    def get_top_fabric(self):
        return self.driver.find_element(By.XPATH, self.select_top_fabric)

    def get_bottom_fabric(self):
        return self.driver.find_element(By.XPATH, self.select_bottom_fabric)

    def get_bottom_type(self):
        return self.driver.find_element(By.XPATH, self.select_bottom_type)

    def get_top_type(self):
        return self.driver.find_element(By.XPATH, self.select_top_type)

    def get_bottom_pattern(self):
        return self.driver.find_element(By.XPATH, self.select_bottom_pattern)

    def get_top_pattern(self):
        return self.driver.find_element(By.XPATH, self.select_top_pattern)

    def get_body_or_garment_size(self):
        return self.driver.find_element(By.XPATH, self.select_body_or_garment_size)

    def get_brand_name(self):
        return self.driver.find_element(By.XPATH, self.select_brand_name)

    def get_gender(self):
        return self.driver.find_element(By.XPATH, self.select_gender)

    def get_usage(self):
        return self.driver.find_element(By.XPATH, self.select_usage)

    def get_quantity(self):
        return self.driver.find_element(By.XPATH, self.select_quantity)

    def get_price(self):
        return self.driver.find_element(By.XPATH, self.select_price)

class Optional_Attributes(baseclass):

    # Initialize logger with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class

    select_bottom_closure = "//div[@id='Bottom Closure']"
    select_wash_care = "//div[@id='Wash Care']"
    select_sustainable = "//div[@id='Sustainable']"
    select_character = "//div[@id='Character']"
    select_multipack_set = "//div[@id='Multipack Set']"
    select_discount = "//div[@id='Discount ']"

    def wait_bottom_closure(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_bottom_closure)

    def wait_wash_care(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_wash_care)

    def wait_sustainable(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_sustainable)

    def wait_character(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_character)

    def wait_multipack_set(self):
        self.wait_for_clickability_of_element(By.XPATH, self.select_multipack_set)

    def wait_discount(self):
        self.wait_for_visibility_of_element(By.XPATH, self.select_discount)

    def get_bottom_closure(self):
        return self.driver.find_elements(By.XPATH, self.select_bottom_closure)

    def get_wash_care(self):
        return self.driver.find_element(By.XPATH, self.select_wash_care)

    def get_sustainable(self):
        return self.driver.find_element(By.XPATH, self.select_sustainable)

    def get_character(self):
        return self.driver.find_elements(By.XPATH, self.select_character)

    def get_multipack_set(self):
        return self.driver.find_elements(By.XPATH, self.select_multipack_set)

    def get_discount(self):
        return self.driver.find_element(By.XPATH, self.select_discount)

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