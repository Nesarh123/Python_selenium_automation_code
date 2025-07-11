# Import necessary modules
import time

import logging
from selenium.common import ElementClickInterceptedException, TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils

class submit(baseclass):
    logs = utils.logger(loglevel=logging.INFO)

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # ---------- LOCATORS ----------
    teams = "//span[contains(text(),'{}')]"
    calender = "//input[@id='date-{}']"
    all_dates = "//div[@class='ant-picker-cell-inner']"
    dates = "//div[@class='ant-picker-cell-inner'][normalize-space()='{}']"
    ok = "//div[@class='ant-picker-dropdown css-sjgk7s ant-picker-dropdown-placement-bottomLeft']//div[@class='ant-picker-panel-container ant-picker-datetime-panel-container']//div[@class='ant-picker-panel-layout']//div//span[contains(text(),'OK')]"
    submit = "//button[@type='submit']"

    # ---------- WAIT METHODS ----------
    def wait_teams(self, assign_team):
        self.wait_for_clickability_of_element(By.XPATH, self.teams.format(assign_team))

    def wait_calender(self, assign_team):
        self.wait_for_clickability_of_element(By.XPATH, self.calender.format(assign_team))

    def wait_all_dates(self):
        self.wait_for_presence_of_element(By.XPATH, self.all_dates)

    def wait_date(self, date):
        self.wait_for_clickability_of_element(By.XPATH, self.dates.format(date))

    def wait_ok(self):
        self.wait_for_presence_of_element(By.XPATH, self.ok)

    def wait_submit(self):
        self.wait_for_clickability_of_element(By.XPATH, self.submit)

    # ---------- GET METHODS ----------
    def get_teams(self, assign_team):
        return self.driver.find_element(By.XPATH, self.teams.format(assign_team))

    def get_calender(self, assign_team):
        return self.driver.find_element(By.XPATH, self.calender.format(assign_team))

    def get_all_dates(self):
        return self.driver.find_elements(By.XPATH, self.all_dates)

    def get_date(self, date):
        xpath = self.dates.format(date)
        return self.driver.find_element(By.XPATH, xpath)

    def get_ok(self):
        return self.driver.find_element(By.XPATH, self.ok)

    def get_submit(self):
        return self.driver.find_element(By.XPATH, self.submit)

    # ---------- ACTION METHODS ----------
    def click_team(self,assign_team):
        for team in assign_team.split(','):
            team = team.strip()
            self.wait_teams(team)
            self.get_teams(team).click()

    def click_date(self, assign_team, date):
        # Define mapping of team_id to calendar table index
        team_calendar_xpath_map = {
            "editor": "(//table[@class='ant-picker-content'])[1]//td",
            "reviewer": "(//table[@class='ant-picker-content'])[2]//td",
            "writer" : "(//table[@class='ant-picker-content'])[3]//td)"
            # Add more team mappings here if needed
        }

        for team in assign_team.split(','):
            team = team.strip()
            team_id = team.lower()

            # Wait for and open the calendar for the given team
            self.wait_calender(team_id)
            self.get_calender(team_id).click()

            try:
                # Wait for the calendar dates to be visible
                self.wait_all_dates()

                # Get corresponding XPath from dictionary
                date_xpath = team_calendar_xpath_map.get(team_id)
                if not date_xpath:
                    raise ValueError(f"No calendar XPath mapping found for team: {team_id}")

                # Get all date elements from the calendar
                date_elements = self.driver.find_elements(By.XPATH, date_xpath)

                # Click on the matching date
                for date_element in date_elements:
                    if date_element.is_displayed() and date_element.text.strip() == date:
                        date_element.click()
                        break

                # Confirm date selection by clicking OK
                self.wait_ok()
                time.sleep(4)
                self.get_ok().click()

            except Exception:
            # Optionally: log or screenshot here
                raise

    def submit_prod(self, assign_team, date):
        """
        Automates Cataloguer selection, calendar date picking, and order submission.
        Fix: Converts float dates like 30.0 → "30" to match actual calendar values.
        """
        self.click_team(assign_team)
        self.logs.info(f"Clicked on {assign_team}")

        # Fix: Convert float to string without decimals
        date_str = str(int(date)) if isinstance(date, float) else str(date)

        self.click_date(assign_team, date_str)
        self.logs.info("Selected the date from calendar")

        self.wait_submit()
        self.get_submit().click()
        self.logs.info("Clicked on Submit to complete the process")