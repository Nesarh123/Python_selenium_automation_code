# Importing necessary modules
import logging
import time
from selenium.webdriver.common.by import By
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils


# Billing class handles the pricing screen actions in the billing module
class Billing(baseclass):
    # Initialize the logger with INFO level
    logs = utils.logger(loglevel = logging.INFO)

    # Constructor to initialize WebDriver and call parent constructor
    def __init__(self, driver):
        super().__init__(driver)  # Initialize baseclass with driver
        self.driver = driver      # Set local driver instance
        self.select_pricing = None # Track which pricing user selects

    # XPath locators for web elements related to pricing
    select_project_level = "//div[contains(text(),'Project Level Pricing')]"
    select_sku_level = "//div[contains(text(),'SKU Level Pricing')]"
    select_word_level = "//div[contains(text(),'Word Level Pricing')]"
    enter_project_price = "//input[@id='totalProjectBilling']"
    enter_sku_price = "//input[@id='companyPricePerSku']"
    enter_sku_freelancer_price = "//input[@id='freelancerPricePerSku']"
    enter_client_price = "//input[@id='companyPricePerWord']"
    enter_word_freelancer_price = "//input[@id='freelancerPricePerWord']"
    next = "//span[normalize-space()='Next']"

    # Wait Methods
    # Waits until the "Project Level Pricing" option is clickable
    def click_project(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_project_level)

    # Waits until the "SKU Level Pricing" option is clickable
    def click_sku(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_sku_level)

    # Waits until the "Word Level Pricing" option is clickable
    def click_word(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.select_word_level)

    # Waits until the price input field for "Total Project Revenue" is visible
    def input_project_price(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.enter_project_price)

    # Waits until the price input field for "Price Per SKU" is visible
    def input_sku_price(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.enter_sku_price)

    # Waits until the price input field for "Freelancer Price Per SKU" is visible
    def input_sku_freelancer_price(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.enter_sku_freelancer_price)

    # Waits until the price input field for "Client Price Per Word" is visible
    def input_client_price(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.enter_client_price)

    # Waits until the price input field for "Freelancer Price Per Word" is visible
    def input_word_freelancer_price(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.enter_word_freelancer_price)

    # Waits until the "Next" button is visible
    def click_next(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.next)


    # Action Methods
    # Project Pricing Method

    def project_pricing(self, project_price):
        self.select_pricing = "project"
        self.click_project().click()
        self.logs.info("Clicked on Project Level Pricing")

        # Enter Project Price if provided
        if project_price and project_price.strip().lower() != "none":
            self.input_project_price().send_keys(str(project_price))
            self.logs.info("Entered Project Level price")
        else:
            self.logs.info("Project price not provided")

    def sku_pricing(self, sku_price, sku_freelancer_price):
        self.select_pricing = "sku"
        self.click_sku().click()
        self.logs.info("Clicked on Sku Level Pricing")

        # Enter SKU Price if provided
        if sku_price and sku_price.strip().lower() != "none":
            self.input_sku_price().send_keys(str(sku_price))
            self.logs.info("Entered SKU price")
        else:
            self.logs.info("SKU price not provided")

        # Enter Freelancer SKU Price if provided
        if sku_freelancer_price and sku_freelancer_price.strip().lower() != "none":
            self.input_sku_freelancer_price().send_keys(str(sku_freelancer_price))
            self.logs.info("Entered Freelancer SKU price")
        else:
            self.logs.info("Freelancer SKU price not provided")


    def word_pricing(self, word_price, word_freelancer_price):
        self.select_pricing = "word"
        self.click_word().click()
        self.logs.info("Clicked on Word Level Pricing")

        # Enter Word Price if provided
        if word_price and word_price.strip().lower() != "none":
            self.input_client_price().send_keys(str(word_price))
            self.logs.info("Entered Word price")
        else:
            self.logs.info("Word price not provided")

        # Enter Freelancer Word Price if provided
        if word_freelancer_price and word_freelancer_price.strip().lower() != "none":
            self.input_word_freelancer_price().send_keys(str(word_freelancer_price))
            self.logs.info("Entered Freelancer Word price")
        else:
            self.logs.info("Freelancer Word price not provided")

    # Performs the complete pricing flow
    def price(self, project_type, project_price, sku_price, sku_freelancer_price, word_price, word_freelancer_price):
        try:
            project_type = project_type.lower()
            self.logs.info(f"Billing flow for project type: {project_type}")

            if project_type in ["cataloging", "other task"]:
                if sku_price:
                    self.select_pricing = "sku"
                    self.sku_pricing(sku_price, sku_freelancer_price)
                else:
                    self.select_pricing = "project"
                    self.project_pricing(project_price)

            elif project_type == "content":
                if word_price:
                    self.select_pricing = "word"
                    self.word_pricing(word_price, word_freelancer_price)
                elif sku_price:
                    self.select_pricing = "sku"
                    self.sku_pricing(sku_price, sku_freelancer_price)
                else:
                    self.select_pricing = "project"
                    self.project_pricing(project_price)
            else:
                self.logs.error("Unsupported project type for billing")
                raise ValueError("Unsupported project type for billing")

            # Click on next
            self.click_next().click()
            self.logs.info("Clicked on Next button")

        except Exception as e:
            self.logs.exception("Billing failed due to exception:")
            raise e