import logging
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils


class SKU_Viewer(baseclass):

    # Initialize logger with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class

    select_tc = ""
    select_mc = ""
    select_description = "//span[contains(normalize-space(),'<p>Solid')]"
    select_style_note = ""
    select_material_and_care = ""
    select_size_and_fit = ""
    select_product_display_name = ""
    select_list_view_name = ""
    select_comments = ""
    select_product_name = ""
    select_occasion = ""
    select_sleeve_length = ""
    select_neck = ""
    select_add_ons = ""
    select_top_fabric = ""
    select_bottom_fabric = ""
    select_bottom_type = ""
    select_top_type = ""
    select_bottom_pattern = ""
    select_top_pattern = ""
    select_body_or_garment = ""
    select_bottom_closure = ""
    select_wash_care = ""
    select_sustainable = ""
    select_character = ""
    select_multipack_set = ""
    select_product_images = ""
    select_brand_name = ""
    select_gender = ""
    select_usage = ""
    select_quantity = ""
    select_discount = ""
    select_price = ""
    select_task_status = ""
    select_actions = ""
