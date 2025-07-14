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
    def wait_login(self):
        self.wait_for_clickability_of_element(By.XPATH, self.login)

    def get_click_login(self):
        return self.driver.find_element(By.XPATH, self.login)

    def wait_email(self):
        self.wait_for_visibility_of_element(By.XPATH, self.email)

    def get_email(self):
        return self.driver.find_element(By.XPATH, self.email)

    def wait_password(self):
        self.wait_for_visibility_of_element(By.XPATH, self.password)

    def get_password(self):
        return self.driver.find_element(By.XPATH, self.password)

    def wait_proceed(self):
        self.wait_for_clickability_of_element(By.XPATH, self.proceed)

    def wait_demo(self, org_name):
        self.wait_for_clickability_of_element(By.XPATH, self.demo.format(org_name))

    def wait_homescreen(self):
        self.wait_for_presence_of_element(By.XPATH, self.homepage_screen)

    def get_demo(self, org_name):
        return self.driver.find_element(By.XPATH, self.demo.format(org_name))

    def get_proceed(self):
        return self.driver.find_element(By.XPATH, self.proceed)

    def get_homescreen(self):
        return self.driver.find_element(By.XPATH, self.homepage_screen)

    # Complete login process using given username and password
    def perform_login(self, username, password, org_name):
        self.wait_login()
        self.get_click_login().click()
        self.logs.info("clicked on login")

        self.wait_email()
        self.get_email().send_keys(username)
        self.logs.info("username entered")

        self.wait_password()
        self.get_password().send_keys(password)
        self.logs.info("password entered")

        self.wait_proceed()
        self.get_proceed().click()
        self.logs.info("clicked on proceed")

        try:
            self.wait_demo(org_name)
            self.get_demo(org_name).click()
            self.logs.info("clicked on demo")
        except StaleElementReferenceException:
            self.logs.warning("StaleElementReferenceException: Retrying demo button click...")
            time.sleep(1)
            self.wait_demo(org_name)
            self.get_demo(org_name).click()
            self.logs.info("Retried and clicked on demo")

        self.wait_homescreen()
        assert self.get_homescreen().is_displayed()