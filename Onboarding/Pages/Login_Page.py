# Importing necessary modules
import logging
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from Onboarding.Bases.Base_class import baseclass
from Onboarding.Utilities.Utils import utils


# Login class inherits from baseclass for reusing common Selenium methods
class Login(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators for login-related web elements (in XPath)
    login = "//div[@class='flex h-full items-center']"
    email = "//input[@id='username']"
    password = "//input[@id='password']"
    proceed = "//button[normalize-space()='Continue']"
    demo = "//button[@type = 'submit']//span[normalize-space() = '{}']"
    homepage_screen = "//div[@class='orders-home-container']"

    # Waits until the login element is clickable
    def click_login(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.login)  # Added return so .click() works

    def input_email(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.email)  # Added return so .send_keys() works

    def input_password(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.password)  # Added return so .send_keys() works

    def click_proceed(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.proceed)  # Added return so .click() works

    def click_demo(self, org_name):
        return self.wait_for_clickability_of_element(By.XPATH,
                                                     self.demo.format(org_name))  # Added return so .click() works

    def assert_homescreen(self):
        return self.wait_for_presence_of_element(By.XPATH,
                                                 self.homepage_screen)  # Added return so .is_displayed() works

    def login_click(self):
        self.click_login().click()
        self.logs.info("clicked on login")

    def email_input(self, username):
        self.input_email().send_keys(username)
        self.logs.info("username entered")

    def password_input(self, password):
        self.input_password().send_keys(password)
        self.logs.info("password entered")

    def proceed_click(self):
        self.click_proceed().click()
        self.logs.info("clicked on proceed")

    def demo_click(self, org_name):
        self.click_demo(org_name).click()
        self.logs.info("clicked on demo")

    # Complete login process using given username and password
    def perform_login(self, username, password, org_name):
        self.login_click()
        self.email_input(username)
        self.password_input(password)
        self.proceed_click()
        try:
            self.demo_click(org_name)
        except StaleElementReferenceException:
            # Handles case where DOM changes before interaction (common in dynamic pages)
            self.logs.warning("StaleElementReferenceException: Retrying demo button click...")
            time.sleep(1)  # Added small delay before retry to ensure element is reloaded
            self.demo_click(org_name)
            self.logs.info("Retried and clicked on demo")
        assert self.assert_homescreen().is_displayed()  # Ensures login success before proceeding
