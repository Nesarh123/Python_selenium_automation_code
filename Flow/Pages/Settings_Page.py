# Import required modules
import time
import logging
import softest
from multiprocessing.util import log_to_stderr
from selenium.common import TimeoutException, ElementClickInterceptedException
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils

class Goto_Settings(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class

    # ----- LOCATOR -----
    settings = "//span[@class='group-label-text tour-step-settings'][normalize-space() = 'Settings']"

    def click_settings(self):
        """Wait for the settings window to be opened"""
        return self.wait_for_clickability_of_element(By.XPATH, self.settings)

    def settings_click(self):
        """Click on the settings window"""
        self.click_settings().click()
        self.logs.info("Settings window opened")

class Personal_And_Organizations(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver, logs):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.logs = logs

    select_organization = "//div[@data-node-key='organization']"

    def click_organization(self):
        """Wait for the organization to be opened"""
        return self.wait_for_clickability_of_element(By.XPATH, self.select_organization)

    def organization_click(self):
        """Click on the organization"""
        self.click_organization().click()
        self.logs.info("Organization window opened")

    class Organization_Page(baseclass):

        class Organization_Information(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Call to baseclass constructor for utility methods
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Logger passed from outside

            # XPath locators
            select_name = "//input[@id='displayName']"  # Input field for organization name
            select_type = "(//label[@title='Type']//following::span[@class='ant-select-selection-item'])[1]"  # Dropdown for org type
            type_select = "//div[@class='ant-select-item-option-content'][normalize-space()='{}']"  # Option inside type dropdown
            select_tan = "//input[@id='tan']"  # Input field for TAN
            select_gst = "//input[@id='gst']"  # Input field for GST
            select_pan = "//input[@id='pan']"  # Input field for PAN

            # Element access methods
            def input_name(self):
                """Wait until the name input is visible and return it."""
                return self.wait_for_visibility_of_element(By.XPATH, self.select_name)

            def click_type(self):
                """Wait until the type dropdown is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH, self.select_type)

            def select_the_type(self, type):
                """Wait for all dropdown options matching the type and return them."""
                return self.wait_for_visibility_of_all_elements(By.XPATH, self.type_select.format(type))

            def input_tan(self):
                """Wait until the TAN input is visible and return it."""
                return self.wait_for_visibility_of_element(By.XPATH, self.select_tan)

            def input_gst(self):
                """Wait until the GST input is visible and return it."""
                return self.wait_for_visibility_of_element(By.XPATH, self.select_gst)

            def input_pan(self):
                """Wait until the PAN input is visible and return it."""
                return self.wait_for_visibility_of_element(By.XPATH, self.select_pan)

            # Input and Click interaction methods
            def name_input(self, name):
                """Enter the organization name into the input field."""
                self.input_name().send_keys(name)
                self.logs.info("Organization name entered")

            def type_click(self, types):
                """Click the type dropdown and select the matching type option."""
                self.click_type().click()
                for option in self.select_the_type(types):
                    if option.text == types:
                        self.driver.execute_script("arguments[0].click();", option)
                self.logs.info("Organization type selected")

            def tan_input(self, tan):
                """Enter the TAN into the input field."""
                self.input_tan().send_keys(tan)
                self.logs.info("Organization TAN entered")

            def gst_input(self, gst):
                """Enter the GST into the input field."""
                self.input_gst().send_keys(gst)
                self.logs.info("Organization GST entered")

            def pan_input(self, pan):
                """Enter the PAN into the input field."""
                self.input_pan().send_keys(pan)
                self.logs.info("Organization PAN entered")

            # High-level form filling method
            def organization_information(self, name, types, tan, gst, pan):
                """
                High-level method to fill all organization information fields.
                Wraps individual methods with error handling.
                """
                try:
                    self.name_input(name)
                    self.type_click(types)
                    self.tan_input(tan)
                    self.gst_input(gst)
                    self.pan_input(pan)
                    self.logs.info("Organization information entered successfully")
                except Exception as e:
                    self.logs.error(f"Organization information entry failed due to: {e}")
                    raise

        class Link_Marketplace(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Call to baseclass constructor for utility methods
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Logger passed from outside

            # XPath locators
            select_connect_organizations = "//span[normalize-space()='Connect Organizations']"  # Connect Organizations button
            select_organization = "//div[@class='ant-select-selection-overflow']"  # Organization selection dropdown
            select_marketplace = "//div[contains(text(),'{}')]"  # Marketplace option based on visible text
            send_button = "//span[normalize-space()='Send Invite']"  # Send Invite button
            cancel_button = "//button[@aria-label='Close']"  # Cancel/Close button for popup/modal

            # Element access methods
            def click_connect_organizations(self):
                """Wait until the 'Connect Organizations' button is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH, self.select_connect_organizations)

            def click_organization(self):
                """Wait until the organization selection dropdown is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH, self.select_organization)

            def click_marketplace(self, marketplace):
                """Wait for all marketplace options matching the text and return them."""
                return self.wait_for_visibility_of_all_elements(By.XPATH, self.select_marketplace.format(marketplace))

            def click_send_button(self):
                """Wait until the 'Send Invite' button is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH, self.send_button)

            def click_cancel_button(self):
                """Wait until the cancel button is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH, self.cancel_button)

            # Interaction methods
            def connect_organization_click(self):
                """Click the 'Connect Organizations' button."""
                self.click_connect_organizations().click()
                self.logs.info("Connect organization button clicked")

            def organization_click(self):
                """Click the organization selection dropdown."""
                self.click_organization().click()
                self.logs.info("Link Organization button clicked")

            def marketplace_select(self, marketplace):
                """Click on the specific marketplace option."""
                for option in self.click_marketplace(marketplace):
                    if option.text == marketplace:
                        option.click()
                self.logs.info("Marketplace selected")

            def send_button_click(self):
                """Click the 'Send Invite' button."""
                self.click_send_button().click()

            # High-level marketplace linking method
            def link_marketplace(self, marketplace):
                """
                High-level method to link a marketplace.
                Wraps interaction steps with error handling.
                """
                try:
                    self.connect_organization_click()
                    self.organization_click()
                    self.marketplace_select(marketplace)
                    self.send_button_click()
                    self.logs.info("Invitation sent to marketplace successfully")
                except Exception as e:
                    self.logs.error(f"Sending invitation to marketplace failed: {e}")
                    raise

        class Teams(baseclass, softest.TestCase):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Call to baseclass constructor for utility methods
                self.driver = driver  # Store WebDriver instance
                self.logs = logs  # Logger passed from outside
                self.settings = Goto_Settings(self.driver)  # Instance to navigate to settings
                self.organization = (self.driver,
                                     self.logs)  # Placeholder for organization handling (might be a class instance later)

            # XPath locators
            select_invite_user = "//span[normalize-space()='Invite New User']"  # Invite new user button
            select_user_email = "//textarea[@id='invitees']"  # Email input field for invitees
            select_invite_type = "//span[@title='Google']"  # Invite type selector (default Google)
            select_type_of_invite = "//div[contains(text(),'{}')]"  # Invite type option
            select_user_roles = "(//span[@class = 'ant-select-selection-search'])[7]"  # User role dropdown
            select_role_of_user = "//div[contains(text(),'{}')]"  # Role option in dropdown
            select_dropdown = "rc-virtual-lis"  # Scrollable role dropdown container
            submit_button = "//span[normalize-space()='Send Invite']"  # Send invite button
            success_message = "//div[@class='description-success']"  # Success message container

            # Element access methods
            def click_invite_user(self):
                """Wait until the 'Invite New User' button is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH, self.select_invite_user)

            def input_user_email(self):
                """Wait until the email input field is visible and return it."""
                return self.wait_for_visibility_of_element(By.XPATH, self.select_user_email)

            def click_invite_type(self):
                """Wait until the invite type selector is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH, self.select_invite_type)

            def click_type_of_invite(self, google_or_email):
                """Wait until the invite type option matching the parameter is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH,
                                                             self.select_type_of_invite.format(google_or_email))

            def click_user_roles(self):
                """Wait until the user roles dropdown is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH, self.select_user_roles)

            def click_dropdown(self):
                """Wait until the scrollable dropdown container is present and return it."""
                return self.wait_for_presence_of_element(By.XPATH, self.select_dropdown)

            def click_role_of_user(self, user_role):
                """Wait until the role option matching the parameter is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH, self.select_role_of_user.format(user_role))

            def click_submit_button(self):
                """Wait until the submit button is clickable and return it."""
                return self.wait_for_clickability_of_element(By.XPATH, self.submit_button)

            def view_success_message(self):
                """Wait until the success message is visible and return it."""
                return self.wait_for_visibility_of_element(By.XPATH, self.success_message)

            # Interaction methods
            def invite_user_click(self):
                """Click the 'Invite New User' button."""
                self.click_invite_user().click()
                self.logs.info("Invite user clicked")

            def user_email_input(self, email):
                """Enter the invitee's email into the email field."""
                self.input_user_email().send_keys(email)
                self.logs.info("User email entered")

            def invite_type_click(self, google_or_email):
                """Click invite type dropdown and select the matching type."""
                self.click_invite_type().click()
                for type in self.click_type_of_invite(google_or_email):
                    if type.text.strip().lower() == google_or_email.lower():
                        type.click()
                        break
                self.logs.info("Invite type selected")

            def role_of_user_click(self, user_role):
                """Select the user role from the dropdown list."""
                self.click_user_roles().click()
                for user in self.click_role_of_user(user_role):
                    if user.text == user_role:
                        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'})", user)
                        time.sleep(2)
                        user.click()
                        return
                self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", self.click_dropdown())
                self.logs.info("User role selected")

            def submit_button_click(self):
                """Click the 'Send Invite' button."""
                self.click_submit_button().click()
                self.logs.info("Submit button clicked")

            def assert_success_message(self):
                """Assert that the success message is displayed correctly."""
                self.soft_assert(self.assertIn("Invitations sent successfully.", self.view_success_message().text))
                self.logs.info("Success message displayed, assertion passed")

            # High-level invite method
            def invite_user_to_organization(self, email, google_or_email, user_role):
                """
                High-level method to invite a user to the organization.
                Includes navigation, input, selection, submission, and verification.
                """
                try:
                    self.settings.settings_click()
                    self.organization.organization_click()
                    self.invite_user_click()
                    self.user_email_input(email)
                    self.invite_type_click(google_or_email)
                    self.role_of_user_click(user_role)
                    self.submit_button_click()
                    self.assert_success_message()
                    self.logs.info("Invitation sent to the user successfully")
                except TimeoutException as e:
                    self.logs.error(e)
                    raise ValueError