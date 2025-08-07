# Importing necessary modules
import logging
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils


# Login class inherits from baseclass for reusing common Selenium methods
class Login(baseclass):
    # Initializing the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor to initialize the WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators for login-related web elements (in XPath)
    login_button = "//div[@class='flex h-full items-center']"
    email = "//input[@id='username']"
    password = "//input[@id='password']"
    proceed = "//button[normalize-space()='Continue']"
    demo = "//button[@type = 'submit']//span[normalize-space() = '{}']"

    # Waits until the login element is clickable
    def click_login(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.login_button)

    # Waits until the email input field is visible
    def input_email(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.email)

    # Waits until the password input field is visible
    def input_password(self):
        return self.wait_for_visibility_of_element(By.XPATH, self.password)

    # Waits until the proceed button is clickable
    def click_proceed(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.proceed)

    # Waits until the organization (demo) button is clickable
    def click_demo(self, org_name):
        return self.wait_for_clickability_of_element(By.XPATH, self.demo.format(org_name))

    # Clicks the login button
    def login_click(self):
        self.click_login().click()
        self.logs.info("clicked on login")

    # Enters the provided username in the email field
    def email_input(self, username):
        self.input_email().send_keys(username)
        self.logs.info("username entered")

    # Enters the provided password in the password field
    def password_input(self, password):
        self.input_password().send_keys(password)
        self.logs.info("password entered")

    # Clicks the proceed button
    def proceed_click(self):
        self.click_proceed().click()
        self.logs.info("clicked on proceed")

    # Clicks on the organization name (demo) button
    def demo_click(self, org_name):
        self.click_demo(org_name).click()
        self.logs.info("clicked on demo")

    # Complete login process using given username, password, and organization name
    def login(self, username, password, org_name):
        try:
            self.login_click()
            self.email_input(username)
            self.password_input(password)
            self.proceed_click()
            self.demo_click(org_name)
            self.logs.info("Login Successful")
        except StaleElementReferenceException:
            self.logs.warning("StaleElementReferenceException: Retrying demo button click...")
            time.sleep(1)
            self.demo_click(org_name)
            self.logs.info("Retried and clicked on demo")