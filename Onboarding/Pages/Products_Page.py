# Importing necessary modules
import logging
import time

from Flow.Pages.Filters_Page import Apply_Filter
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
            self.actions = ActionChains(self.driver)  # Initialize ActionChains for advanced mouse/keyboard actions

        # XPath locator for the second view selection dropdown
        select_view_button = "(//span[@class = 'ant-select-selection-item'])[2]"
        # XPath locator for selecting a specific view option by name
        select_view = "//div[@class = 'ant-select-item-option-content']//span[contains(text(),'{}')]"

        # Wait until the view selection dropdown is clickable
        def click_view_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.select_view_button)

        # Wait until all matching view options are visible
        def click_view(self, view):
            return self.wait_for_visibility_of_all_elements(By.XPATH, self.select_view.format(view))

        # Click on the view selection dropdown
        def view_button_click(self):
            self.click_view_button().click()
            self.logs.info("View button clicked")

        # Click on the specific view from the list
        def view_click(self, view):
            elements = self.click_view(view)  # Get all elements matching the view text
            for element in elements:
                if element.text == view:  # Ensure we click the exact match
                    element.click()
            self.logs.info("View clicked")

        # High-level method to perform full view selection process
        def view_select(self, view):
            """
            High-level method to select a specific view.
            Combines clicking the dropdown and selecting the matching view.
            """
            try:
                self.view_button_click()  # Open dropdown
                self.view_click(view)  # Select the desired view
                self.logs.info("View Selected")
            except Exception as e:
                self.logs.error(f"Unable to select view : {e}")
                raise

    class View_Creation_And_Updation_Reusable_Methods_(baseclass):
        def __init__(self, driver, logs):
            super().__init__(driver)
            self.driver = driver
            self.logs = logs
            self.actions = ActionChains(self.driver)  # Initialize ActionChains for advanced actions
            self.select_view = View.View_Selection(self.driver,
                                                   self.logs)  # Create View_Selection instance for reusability

        # XPath locator for "Create New View" button
        create_view_button = "//span[normalize-space()='Create New View']"
        # XPath locator for the view name input field
        name_field = "//input[@id='name']"
        # XPath locator for view option checkboxes by label text
        checkboxes = "//span[@class='ant-checkbox-label'][normalize-space()='{}']"

        # Wait until the "Create New View" button is clickable
        def click_create_view_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.create_view_button)

        # Wait until the name input field is visible
        def input_name(self):
            return self.wait_for_visibility_of_element(By.XPATH, self.name_field)

        # Wait until all checkboxes matching the given label text are visible
        def select_checkbox(self, view_options):
            return self.wait_for_visibility_of_all_elements(By.XPATH, self.checkboxes.format(view_options))

        # Click on the "Create New View" button
        def create_view_button_click(self):
            self.click_create_view_button().click()
            self.logs.info("View button clicked")

        # Enter the provided view name in the name field
        def name_input(self, view_name):
            self.input_name().send_keys(view_name)
            self.logs.info("View name added successfully")

        # Select a checkbox matching the given view option label
        def checkbox_select(self, view_options):
            for option in self.select_checkbox(view_options):
                if option.text.strip() == view_options:  # Ensure exact label match before clicking
                    option.click()
            self.logs.info("Unchecked the unnecessary views and only necessary views are selected")

        # High-level reusable method for both view creation and updation process
        def view_creation_and_updation_reusable_methods(self, view, view_name, view_options):
            """
            Reusable workflow that:
            1. Selects the given view.
            2. Clicks on the 'Create New View' button.
            3. Inputs the new view name.
            4. Selects the specified view options.
            This method can be used for both creating a new view and updating an existing one.
            """
            try:
                self.select_view.view_select(view)  # Step 1: Select the view
                time.sleep(5)  # Temporary delay to ensure elements load (can be replaced with explicit wait)
                self.create_view_button_click()  # Step 2: Click 'Create New View'
                self.name_input(view_name)  # Step 3: Enter the view name
                self.checkbox_select(view_options)  # Step 4: Select necessary view options
            except Exception as e:
                self.logs.error(f"Unable to create or update view: {e}")
                raise

    class View_Creation(baseclass):
        # Constructor to initialize the WebDriver instance
        def __init__(self, driver, logs):
            super().__init__(driver)
            self.driver = driver
            self.logs = logs
            self.actions = ActionChains(self.driver)  # Initialize ActionChains for advanced interactions
            # Create reusable methods instance for view creation and updation
            self.reuse_view_methods = View.View_Creation_And_Updation_Reusable_Methods_(self.driver, self.logs)

        # XPath locator for OK button in the modal
        ok_button = "//div[@class='ant-modal-footer']//div//div//button[@type='button']"
        # XPath locator for "Create New" button
        create_new_button = "//span[normalize-space()='Create New']"
        # XPath locator for "Cancel" button
        cancel_button = "//span[normalize-space()='Cancel']"

        name_field_error = "//div[@class='ant-form-item-explain-error']"

        # Wait until the OK button is clickable
        def click_ok_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.ok_button)

        # Wait until the "Create New" button is clickable
        def click_create_new_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.create_new_button)

        def view_name_field_error(self):
            return self.wait_for_visibility_of_element(By.XPATH, self.name_field_error)

        # Wait until the "Cancel" button is clickable
        def click_cancel_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.cancel_button)

        # Click the OK button
        def ok_button_click(self):
            self.click_ok_button().click()
            self.logs.info("Ok button clicked")

        # Click the "Create New" button
        def create_new_button_click(self):
            self.click_create_new_button().click()
            self.logs.info("Create new view button clicked")

        # High-level method to create a new view
        def create_new_view(self, view, view_name, view_options):
            try:
                # Reuse common steps for selecting view, adding name, and selecting options
                self.reuse_view_methods.view_creation_and_updation_reusable_methods(view, view_name, view_options)
                self.ok_button_click()  # Confirm creation
                self.create_new_button_click()  # Finalize new view creation
                self.logs.info("New view created successfully")
            except self.view_name_field_error().is_displayed():
                self.logs.error(f"Name field is empty")
                return
            except Exception as e:
                self.logs.error(f"Unable to create new view : {e}")
                raise

    class View_Updation(baseclass):
        def __init__(self, driver, logs):
            super().__init__(driver)
            self.driver = driver
            self.logs = logs
            self.actions = ActionChains(self.driver)
            self.reuse_view_methods = View.View_Creation_And_Updation_Reusable_Methods_(self.driver, self.logs)
            self.create_view = View.View_Creation(self.driver, self.logs)

        # XPath locator for "Update Existing" button
        update_existing_button = "//span[normalize-space()='Update Existing']"

        def click_update_existing_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.update_existing_button)

        def update_existing_button_click(self):
            self.click_update_existing_button().click()
            self.logs.info("Update existing button clicked")

        def update_existing_view(self, view, view_name, view_options):
            try:
                self.reuse_view_methods.view_creation_and_updation_reusable_methods(view, view_name,view_options)
                self.create_view.ok_button_click()
                self.update_existing_button_click()
                self.logs.info("View updated successfully")
            except Exception as e:
                self.logs.error(f"Unable to update new view : {e}")
                raise


class Visible_Columns_Filter(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        # For performing advanced user interactions (like hover, click)
        self.actions = ActionChains(self.driver)

    # XPath locator for the "Visible Columns" dropdown button
    visible_column_button = "//div[@class = 'ant-select-selection-overflow']//following::span[normalize-space(text())='Visible Columns']"

    # XPath locator for specific visible column option based on its name
    visible_column_options = "//span[normalize-space() = '{}']"

    # Wait until the "Visible Columns" dropdown button is clickable
    def click_visible_column_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.visible_column_button)

    # Wait until all matching visible column options are present in the DOM
    def click_visible_column_options(self, visible_column_options):
        return self.wait_for_visibility_of_all_elements(By.XPATH,
                                                        self.visible_column_options.format(visible_column_options))

    # Perform click action on the "Visible Columns" button
    def visible_column_click(self):
        element = self.click_visible_column_button()  # Get the element
        self.actions.move_to_element(element).click().perform()  # Move and click
        self.logs.info("Visible column button clicked")

    # Select a specific visible column option from the dropdown
    def visible_columns_options_select(self, visible_column_options):
        for option in self.click_visible_column_options(visible_column_options):
            if option.text.strip() == visible_column_options.strip():
                option.click()
        self.logs.info("Selected the visible_columns_options")

    # High-level method to filter and display specific visible columns
    def visible_columns_filtered(self, visible_column_options):
        try:
            self.click_visible_column_button()  # Ensure dropdown is open
            self.click_visible_column_options(visible_column_options)  # Ensure options are visible
            self.logs.info(f"{visible_column_options} columns are being displayed")
        except Exception as e:
            self.logs.error(f"Unable to select the visible columns due to: {e}")
            raise

class Filters(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    filter_button = "//span[normalize-space()='Filters']"

    def click_filter_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.filter_button)

    def filter_button_click(self):
        try:
            self.click_filter_button().click()
            self.logs.info("Filter button clicked")
        except Exception as e:
            self.logs.error(f"Unable to click the filter button due to: {e}")
            raise

    class Marketplace_Mapping(baseclass):
        # Constructor to initialize the WebDriver instance
        def __init__(self, driver, logs):
            super().__init__(driver)
            self.driver = driver
            self.logs = logs
            self.filters = Filters(driver)

        marketplace_mapping_button = "//span[contains(@class,'ant-collapse-header-text')]//span[contains(text(),'Marketplace Mapping')]"
        marketplace_mapping_options = "//span[@class = 'ant-checkbox-label'][normalize-space()='{}']"

        def click_marketplace_mapping_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.marketplace_mapping_button)

        def select_marketplace_mapping_options(self, marketplace_mapping_options):
            return self.wait_for_visibility_of_all_elements(By.XPATH, self.marketplace_mapping_options.format(marketplace_mapping_options))

        def marketplace_mapping_button_click(self):
            self.click_marketplace_mapping_button().click()
            self.logs.info("Marketplace mapping button clicked")

        def marketplace_mapping_options_select(self, marketplace_mapping_options):
            for option in self.select_marketplace_mapping_options(marketplace_mapping_options):
                if option.text.strip() == marketplace_mapping_options.strip():
                    option.click()
            self.logs.info("Selected the marketplace mapping options")

        def marketplace_mapping(self, marketplace_mapping_options):
            try:
                self.filters.filter_button_click()
                self.marketplace_mapping_button_click()
                self.marketplace_mapping_options_select(marketplace_mapping_options)
                self.logs.info("Filtered marketplace mapping")
            except Exception as e:
                self.logs.error(f"Unable to filter the marketplace mapping due to: {e}")
                raise

    class New_Tax_Float(baseclass):
        # Constructor to initialize the WebDriver instance
        def __init__(self, driver, logs):
            super().__init__(driver)
            self.driver = driver
            self.logs = logs
            self.actions = ActionChains(self.driver)
            self.filters = Filters(driver)

        new_tax_float_button = "//span[contains(@class,'ant-collapse-header-text')]//span[contains(text(),'New_Tax_Float')]"
        new_tax_float_type = "(//span[contains(@title,'Equal')][normalize-space()='Equal'])[1]"
        new_tax_float_type_options = "//div[contains(@id, 'New_Tax_Float')]//div[@title = '{}']"
        new_tax_float_textarea = "//input[@id='New_Tax_Float']"

        def click_new_tax_float_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.new_tax_float_button)

        def click_new_tax_float_type(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.new_tax_float_type)

        def select_new_tax_float_type(self, new_tax_float_options):
            return self.wait_for_visibility_of_all_elements(By.XPATH, self.new_tax_float_type_options.format(new_tax_float_options))

        def input_new_tax_float_textarea(self):
            return self.wait_for_visibility_of_element(By.XPATH, self.new_tax_float_textarea)

        def new_tax_float_click(self):
            self.click_new_tax_float_button().click()
            self.logs.info("New tax float button clicked")

        def new_tax_float_type_click(self):
            self.click_new_tax_float_type().click()
            self.logs.info("New tax float type button clicked")

        def new_tax_float_type_select(self, new_tax_float_options):
            for element in self.select_new_tax_float_type(new_tax_float_options):
                if element.text.strip() == new_tax_float_options.strip():
                    self.actions.move_to_element(element).click().perform()
            self.logs.info("Selected the new tax float type")

        def new_tax_float_textarea_input(self, new_tax_float):
            self.input_new_tax_float_textarea().send_keys(new_tax_float)
            self.logs.info("New Tax Float text input added")

        def new_tax_float(self, new_tax_float_options, new_tax_float):
            try:
                self.new_tax_float_click()
                self.new_tax_float_type_click()
                self.new_tax_float_type_select(new_tax_float_options)
                self.new_tax_float_textarea_input(new_tax_float)
                self.logs.info("Filtered new tax float text")
            except Exception as e:
                self.logs.error(f"Unable to click the new tax float text due to: {e}")
                raise

    class New_Tax_Int(baseclass):
        # Constructor to initialize the WebDriver instance
        def __init__(self, driver, logs):
            super().__init__(driver)
            self.driver = driver
            self.logs = logs
            self.actions = ActionChains(self.driver)
            self.filters = Filters(driver)

        new_tax_int_button = "//span[contains(@class,'ant-collapse-header-text')]//span[contains(text(),'New_Tax_Int')]"
        new_tax_int_type = "(//span[contains(@title,'Equal')][normalize-space()='Equal'])[2]"
        new_tax_int_type_options = "//div[contains(@id, 'New_Tax_Int')]//div[@title = '{}']"
        new_tax_int_textarea = "//input[@id='New_Tax_Int']"

        def click_new_tax_int_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.new_tax_int_button)

        def click_new_tax_int_type(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.new_tax_int_type)

        def select_new_tax_int_type(self, new_tax_int_options):
            return self.wait_for_visibility_of_all_elements(By.XPATH, self.new_tax_int_type_options.format(new_tax_int_options))

        def input_new_tax_int_textarea(self):
            return self.wait_for_visibility_of_element(By.XPATH, self.new_tax_int_textarea)

        def new_tax_int_click(self):
            self.click_new_tax_int_button().click()
            self.logs.info("New tax int button clicked")

        def new_tax_int_type_click(self):
            self.click_new_tax_int_type().click()
            self.logs.info("New tax int type button clicked")

        def new_tax_int_type_select(self, new_tax_int_options):
            for element in self.select_new_tax_int_type(new_tax_int_options):
                if element.text.strip() == new_tax_int_options.strip():
                    self.actions.move_to_element(element).click().perform()
            self.logs.info("Selected the new tax int type")

        def new_tax_int_textarea_input(self, new_tax_int):
            self.input_new_tax_int_textarea().send_keys(new_tax_int)
            self.logs.info("New tax int text input added")

        def new_tax_int(self, new_tax_int_options, new_tax_int):
            try:
                self.new_tax_int_click()
                self.new_tax_int_type_click()
                self.new_tax_int_type_select(new_tax_int_options)
                self.new_tax_int_textarea_input(new_tax_int)
                self.logs.info("Filtered new tax float text")
            except Exception as e:
                self.logs.error(f"Unable to click the new tax float text due to: {e}")
                raise


    class Apply_Filters(baseclass):
        def __init__(self, driver, logs):
            super().__init__(driver)
            self.driver = driver
            self.logs = logs

        apply_filters_button = "//button[@type='submit']"

        def click_apply_filters_button(self):
            return self.wait_for_clickability_of_element(By.XPATH, self.apply_filters_button)

        def apply_filters_button_click(self):
            self.click_apply_filters_button().click()
            self.logs.info("Apply filters button clicked")

        def apply_filters(self):
            try:
                self.apply_filters_button_click()
                self.logs.info("Filter applied successfully")
            except Exception as e:
                self.logs.error(f"Unable to apply filters due to: {e}")
                raise

class Products_Variants_Toggle(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.actions = ActionChains(self.driver)  # For performing advanced user interactions

    toggle_button = "(//span[@class = 'ant-dropdown-trigger'])[1]"
    product_variant_button = "//span[@class = 'ant-dropdown-menu-title-content']//span[normalize-space() = '{}']"

    def click_toggle_button(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.toggle_button)

    def click_product_variant_button(self, products_or_variants):
        return self.wait_for_clickability_of_element(By.XPATH, self.product_variant_button.format(products_or_variants))

    def toggle_button_click(self):
        self.click_toggle_button().click()
        self.logs.info("Products/Variants toggle button clicked")

    def product_variant_button_click(self, products_or_variants):
        self.click_product_variant_button(products_or_variants).click()
        self.logs.info("Products/Variants button clicked")

    def toggle_product_variant_button(self, products_or_variants):
        try:
            self.toggle_button_click()
            self.product_variant_button_click(products_or_variants)
            self.logs.info(f"Navigated to {products_or_variants} page")
        except Exception as e:
            self.logs.error(f"Unable to navigate to {products_or_variants} page due to: {e}")
            raise

class Product_Table(baseclass):
    class Product_Table(baseclass):

        class Publish_To_Marketplace(baseclass):
            # Initializing the logger for this class with INFO level
            logs = utils.logger(loglevel=logging.INFO)

            # Constructor to initialize the WebDriver instance
            def __init__(self, driver):
                super().__init__(driver)
                self.driver = driver
                self.actions = ActionChains(self.driver)  # For advanced user interactions
                self.help = View.View_Selection(self.driver)  # Helper class for view selection

            # XPath locators
            select_cell_value = "//span[contains(normalize-space(.), '{}')]"  # Cell value containing specific variant ID
            checkboxes_list = "//div[contains(@class,'rg-cell rg-checkboxCell-cell')]"  # All checkboxes in the product table
            publish_to_marketplace_button = "//div[contains(@class,'rg-cell rg-checkboxCell-cell')]"  # Publish button locator
            marketplace_button = "//span[normalize-space()='{}']"  # Specific marketplace option by name
            market_place = "//div[@class='ant-modal-mask']"  # Modal overlay for marketplace selection
            confirm_button = "//span[normalize-space()='Confirm']"  # Confirm button locator
            proceed_confirmation_button = "//span[normalize-space()='YES']"  # Final confirmation "YES" button

            # Wait until a specific cell value is visible
            def view_cell_value(self, id_variant):
                return self.wait_for_visibility_of_element(By.XPATH, self.select_cell_value.format(id_variant))

            # Wait until all checkboxes in the table are visible
            def click_checkboxes_list(self):
                return self.wait_for_visibility_of_all_elements(By.XPATH, self.checkboxes_list)

            # Wait until publish button is clickable
            def click_publish_to_marketplace_button(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.publish_to_marketplace_button)

            # Wait until specific marketplace option is clickable
            def click_marketplace_button(self, marketplace):
                return self.wait_for_clickability_of_element(By.XPATH, self.marketplace_button.format(marketplace))

            # Wait until marketplace modal is visible
            def click_market_place(self):
                return self.wait_for_visibility_of_all_elements(By.XPATH, self.market_place)

            # Wait until confirm button is clickable
            def click_confirm_button(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.confirm_button)

            # Wait until proceed confirmation button is clickable
            def click_proceed_confirmation_button(self):
                return self.wait_for_clickability_of_element(By.XPATH, self.proceed_confirmation_button)

            # Click the checkbox corresponding to a specific variant ID
            def checkbox_click(self, id_variant):
                for checkbox in self.click_checkboxes_list():
                    if self.view_cell_value(id_variant).text.strip() == id_variant:
                        checkbox.click()
                        break
                self.logs.info("Checkbox is clicked")

            # Click the publish to marketplace button
            def publish_to_marketplace_button_click(self):
                self.click_publish_to_marketplace_button().click()
                self.logs.info("Publish to marketplace button is clicked")

            # Click the specified marketplace option
            def marketplace_button_click(self, marketplace):
                try:
                    for option in self.click_marketplace_button(marketplace):
                        if option.text.strip() == str(marketplace):
                            # Scroll into view before clicking
                            self.driver.execute_script("arguments[0].scrollIntoView(true);", option)
                            option.click()
                        self.logs.info(f"Marketplace '{marketplace}' selected")
                except Exception as e:
                    self.logs.error(f"Could not select marketplace '{marketplace}': {e}")
                    raise

            # Click the confirm button in marketplace modal
            def confirm_button_click(self):
                self.click_confirm_button().click()
                self.logs.info("Confirm button is clicked")

            # Click the final "YES" button to proceed
            def proceed_confirmation_button_click(self):
                self.click_proceed_confirmation_button().click()
                self.logs.info("Proceed confirmation button is clicked")

            # High-level method to publish a variant to a specific marketplace
            def publish_to_marketplace(self, view, variant, marketplace):
                time.sleep(2)  # Allow time for elements to load
                self.help.view_select(view)  # Switch to the specified view
                self.checkbox_click(variant)  # Select the checkbox for the variant
                self.publish_to_marketplace_button_click()  # Click publish button
                self.marketplace_button_click(marketplace)  # Choose marketplace
                self.confirm_button_click()  # Click confirm
                self.proceed_confirmation_button_click()  # Click YES to proceed
                self.logs.info("Marketplace is selected")
