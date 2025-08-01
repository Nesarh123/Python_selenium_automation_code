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

    def wait_settings(self):
        """Wait for the settings window to be opened"""
        self.wait_for_clickability_of_element(By.XPATH, self.settings)

    def get_settings(self):
        """Get the settings window"""
        return self.driver.find_element(By.XPATH, self.settings)

    def click_settings(self):
        """Click on the settings window"""
        self.wait_settings()
        self.get_settings().click()
        self.logs.info("Settings window opened")

class Settings_Page(baseclass):
    # Logger instance initialized with INFO level for debugging and reporting
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver, logs):
        super().__init__(driver)  # Call to baseclass constructor for utility methods
        self.driver = driver  # Assign driver for local use in this class
        self.logs = logs

    select_organization = "//div[@data-node-key='organization']"

    def wait_organization(self):
        """Wait for the organization to be opened"""
        self.wait_for_clickability_of_element(By.XPATH, self.select_organization)

    def get_organization(self):
        """Get the organization"""
        return self.driver.find_element(By.XPATH, self.select_organization)

    def click_organization(self):
        """Click on the organization"""
        self.wait_organization()
        self.get_organization().click()
        self.logs.info("Organization window opened")

    class Organization_Page(baseclass):

        class Organization_Information(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)  # Call to baseclass constructor for utility methods
                self.driver = driver  # Assign driver for local use in this class
                self.logs = logs

            select_name = "//input[@id='displayName']"
            select_type = "//span[@title='Brand']"
            select_tan = "//input[@id='tan']"
            select_gst = "//input[@id='gst']"
            select_pan = "//input[@id='pan']"

            def wait_name(self):
                """Wait for the name to be opened"""
                self.wait_for_visibility_of_element(By.XPATH, self.select_name)

            def wait_type(self):
                """Wait for the type to be opened"""
                self.wait_for_clickability_of_element(By.XPATH, self.select_type)

            def wait_tan(self):
                """Wait for the tan to be opened"""
                self.wait_for_visibility_of_element(By.XPATH, self.select_tan)

            def wait_gst(self):
                """Wait for the gst be opened"""
                self.wait_for_clickability_of_element(By.XPATH, self.select_gst)

            def wait_pan(self):
                """Wait for the pan to be opened"""
                self.wait_for_clickability_of_element(By.XPATH, self.select_pan)

            def get_name(self):
                """Get the name"""
                return self.driver.find_element(By.XPATH, self.select_name)

            def get_type(self):
                """Get the type"""
                return self.driver.find_element(By.XPATH, self.select_type)

            def get_tan(self):
                """Get the tan"""
                return self.driver.find_element(By.XPATH, self.select_tan)

            def get_gst(self):
                """Get the gst"""
                return self.driver.find_element(By.XPATH, self.select_gst)

            def get_pan(self):
                """Get the pan"""
                return self.driver.find_element(By.XPATH, self.select_pan)

        class Linked_Marketplace(baseclass):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs

            select_connect_organizations = "//span[normalize-space()='Connect Organizations']"

            def wait_connect_organizations(self):
                """Wait for the organizations to be opened"""
                self.wait_for_clickability_of_element(By.XPATH, self.select_connect_organizations)

            def get_connect_organizations(self):
                """Get the organizations"""
                return self.driver.find_element(By.XPATH, self.select_connect_organizations)

        class Teams(baseclass, softest.TestCase):
            def __init__(self, driver, logs):
                super().__init__(driver)
                self.driver = driver
                self.logs = logs
                self.settings = Goto_Settings(self.driver)
                self.organization = Settings_Page(self.driver, self.logs)

            select_invite_user = "//span[normalize-space()='Invite New User']"
            select_user_email = "//textarea[@id='invitees']"
            select_invite_type = "//span[@title='Google']"
            select_type_of_invite = "//div[contains(text(),'{}')]"
            select_user_roles = "(//span[@class = 'ant-select-selection-search'])[7]"
            select_role_of_user = "//div[contains(text(),'{}')]"
            select_dropdown = "rc-virtual-lis"
            submit_button = "//span[normalize-space()='Send Invite']"
            success_message = "//div[@class='description-success']"

            def wait_invite_user(self):
                """Wait for the invite user to be opened"""
                self.wait_for_clickability_of_element(By.XPATH, self.select_invite_user)

            def wait_user_email(self):
                """Wait for the user to be opened"""
                self.wait_for_visibility_of_element(By.XPATH, self.select_user_email)

            def wait_invite_type(self):
                """Wait for the invite type to be opened"""
                self.wait_for_clickability_of_element(By.XPATH, self.select_invite_type)

            def wait_type_of_invite(self, google_or_email):
                """Wait for the type of invitation to be sent to the user"""
                self.wait_for_clickability_of_element(By.XPATH, self.select_type_of_invite.format(google_or_email))

            def wait_user_roles(self):
                """Wait for the user roles to be opened"""
                self.wait_for_clickability_of_element(By.XPATH, self.select_user_roles)

            def wait_dropdown(self):
                """Wait for the dropdown to be opened"""
                self.wait_for_presence_of_element(By.XPATH, self.select_dropdown)

            def wait_role_of_user(self, user_role):
                """Wait for the user role to be opened"""
                self.wait_for_clickability_of_element(By.XPATH, self.select_role_of_user.format(user_role))

            def wait_submit_button(self):
                """Wait for the submit button to be opened"""
                self.wait_for_clickability_of_element(By.XPATH, self.submit_button)

            def wait_success_message(self):
                """Wait for the success message to appear"""
                self.wait_for_visibility_of_element(By.XPATH, self.success_message)


            def get_invite_user(self):
                """Get the invite user"""
                return self.driver.find_element(By.XPATH, self.select_invite_user)

            def get_user_email(self):
                """Get the user's email"""
                return self.driver.find_element(By.XPATH, self.select_user_email)

            def get_invite_type(self):
                """Get the invite type"""
                return self.driver.find_element(By.XPATH, self.select_invite_type)

            def get_type_of_invite(self, google_or_email):
                """Get the type of the invite sent to the user"""
                return self.driver.find_elements(By.XPATH, self.select_type_of_invite.format(google_or_email))

            def get_user_roles(self):
                """Get the user role"""
                return self.driver.find_element(By.XPATH, self.select_user_roles)

            def get_dropdown(self):
                """Get the dropdown"""
                return self.driver.find_element(By.CLASS_NAME, self.select_dropdown)

            def get_role_of_user(self, user_role):
                """Get the role of the user"""
                return self.driver.find_elements(By.XPATH, self.select_role_of_user.format(user_role))

            def get_submit_button(self):
                """Get the submit button"""
                return self.driver.find_element(By.XPATH, self.submit_button)

            def get_success_message(self):
                """Get the success message"""
                return self.driver.find_element(By.XPATH, self.success_message)

            def click_invite_user(self):
                """Click on the invite user"""
                self.wait_invite_user()
                self.get_invite_user().click()
                self.logs.info("Invite user clicked")

            def send_user_email(self, email):
                """Click on the user's email"""
                self.wait_user_email()
                self.get_user_email().send_keys(email)
                self.logs.info("User email clicked")

            def click_invite_type(self, google_or_email):
                """Click on the invite type"""
                self.wait_invite_type()
                self.get_invite_type().click()
                self.wait_type_of_invite(google_or_email)
                for type in self.get_type_of_invite(google_or_email):
                    if type.text.strip().lower() == google_or_email.lower():
                        type.click()
                        break
                self.logs.info("Invite Type Clicked")


            def click_role_of_user(self, user_role):
                """Click on the role of the user"""
                self.wait_user_roles()
                self.get_user_roles().click()
                self.wait_role_of_user(user_role)
                for user in self.get_role_of_user(user_role):
                    if user.text == user_role:
                        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'})", user)
                        time.sleep(2)
                        user.click()
                        return
                self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", self.wait_dropdown())
                self.logs.info("User role is selected")

            def click_submit_button(self):
                """Click on the submit button"""
                self.wait_submit_button()
                self.get_submit_button().click()
                self.logs.info("Submit button clicked")

            def assert_success_message(self):
                """Assert that the success message is displayed"""
                self.wait_success_message()
                self.soft_assert(self.assertIn("Invitations sent successfully.", self.get_success_message().text))
                self.logs.info("Success message displayed, assertion succeeded")

            def invite_user_to_organization(self, email, google_or_email, user_role):
                """Invite user to organization"""
                try:
                    self.settings.click_settings()
                    self.organization.click_organization()
                    self.click_invite_user()
                    self.send_user_email(email)
                    self.click_invite_type(google_or_email)
                    self.click_role_of_user(user_role)
                    self.click_submit_button()
                    self.assert_success_message()
                    self.logs.info("Invitation is sent to the user")
                except TimeoutException as e:
                    self.logs.error(e)
                    raise ValueError



