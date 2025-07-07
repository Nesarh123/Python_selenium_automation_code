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
    all_dates = "(//td[@title])"
    dates = "//div[@class='ant-picker-cell-inner'][normalize-space()='{}']"
    ok = "//span[normalize-space()='OK']"
    submit = "//button[@type='submit']"

    # ---------- WAIT METHODS ----------
    def wait_teams(self, assign_team):
        self.wait_for_clickability_of_element(By.XPATH, self.teams.format(assign_team))

    def wait_calender(self, assign_team):
        self.wait_for_clickability_of_element(By.XPATH, self.calender.format(assign_team))

    def wait_all_dates(self):
        self.wait_for_clickability_of_element(By.XPATH, self.all_dates)

    def wait_date(self, date):
        self.wait_for_clickability_of_element(By.XPATH, self.dates.format(date))

    def wait_ok(self):
        self.wait_for_clickability_of_element(By.XPATH, self.ok)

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
        # Iterate through each role (e.g., "Editor", "Reviewer") in the comma-separated assign_team string
        for team in assign_team.split(','):
            team = team.strip()  # Remove extra whitespace from role name
            team_id = team.lower()  # Convert role to lowercase (used in input field IDs)

            # Wait for the calendar input for this role and click it to open the calendar popup
            self.wait_calender(team_id)
            self.get_calender(team_id).click()

            try:
                # Wait until all dates in the calendar are visible
                self.wait_all_dates()

                # If team is Editor, find the first calendar popup table and click the matching date
                if team_id == "editor":
                    dates_editor = self.driver.find_elements(By.XPATH, "(//table[@class='ant-picker-content'])[1]//td")
                    for date_element in dates_editor:
                        if date_element.is_displayed() and date_element.text.strip() == date:
                            date_element.click()  # Click the desired date
                            break

                # If team is Reviewer, find the second calendar popup table and click the matching date
                if team_id == "reviewer":
                    dates_reviewer = self.driver.find_elements(By.XPATH,
                                                               "(//table[@class='ant-picker-content'])[2]//td")
                    for date_element in dates_reviewer:
                        if date_element.is_displayed() and date_element.text.strip() == date:
                            date_element.click()  # Click the desired date
                            break

                # Wait for the visible OK button (of the currently open calendar popup) and click it to confirm the date
                self.wait_ok()
                self.get_ok().click()

            except Exception:
                # Raise any exceptions encountered during the date selection process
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