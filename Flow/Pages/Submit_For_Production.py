# Import necessary modules
import time
import logging
from selenium.webdriver.common.by import By
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils

class Submit(baseclass):
    # Initialize the logger for this class with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: accepts the Selenium WebDriver instance
    def __init__(self, driver):
        super().__init__(driver)  # Initialize baseclass with driver
        self.driver = driver      # Store driver for local use

    # ---------- LOCATORS ----------
    teams = "//span[contains(text(),'{}')]"  # XPath to select a team by name
    calender = "//input[@id='date-{}']"      # XPath for calendar input for each team
    all_dates = "//div[@class='ant-picker-cell-inner']"  # All visible date cells in the calendar
    dates = "//div[@class='ant-picker-cell-inner'][normalize-space()='{}']"  # Specific date cell
    ok = ("//div[@class='ant-picker-dropdown css-sjgk7s ant-picker-dropdown-placement-bottomLeft']"
          "//div[@class='ant-picker-panel-container ant-picker-datetime-panel-container']"
          "//div[@class='ant-picker-panel-layout']//div//span[contains(text(),'OK')]")  # OK button in calendar
    submit = "//button[@type='submit']"  # Submit button

    # ---------- WAIT METHODS ----------
    def click_teams(self, assign_team):
        """Wait for and return the team element."""
        return self.wait_for_clickability_of_element(By.XPATH, self.teams.format(assign_team))

    def click_calender(self, assign_team):
        """Wait for and return the calendar input element for the given team."""
        return self.wait_for_clickability_of_element(By.XPATH, self.calender.format(assign_team))

    def click_all_dates(self):
        """Wait for visibility of all date cells."""
        return self.wait_for_visibility_of_all_elements(By.XPATH, self.all_dates)

    def click_date(self, date):
        """Wait for and return a specific date element."""
        return self.wait_for_clickability_of_element(By.XPATH, self.dates.format(date))

    def click_ok(self):
        """Wait for and return the OK button in the calendar popup."""
        return self.wait_for_clickability_of_element(By.XPATH, self.ok)

    def click_submit(self):
        """Wait for and return the Submit button."""
        return self.wait_for_clickability_of_element(By.XPATH, self.submit)

    # ---------- ACTION METHODS ----------
    def teams_click(self, assign_team):
        """Click on one or multiple teams (comma-separated)."""
        for team in assign_team.split(','):
            team = team.strip()
            self.click_teams(team).click()

    def date_click(self, assign_team, date):
        """
        Select a date for each assigned team.
        Uses a dictionary to map team IDs to specific calendar table indices.
        """
        team_calendar_xpath_map = {
            "editor": "(//table[@class='ant-picker-content'])[1]//td",
            "reviewer": "(//table[@class='ant-picker-content'])[2]//td",
            "writer": "(//table[@class='ant-picker-content'])[3]//td)"
            # Add more team mappings here if needed
        }

        for team in assign_team.split(','):
            team = team.strip()
            team_id = team.lower()

            # Open the calendar for the team
            self.click_calender(team_id).click()

            try:
                # Wait for the calendar dates to be visible
                self.click_all_dates()

                # Get XPath for the given team calendar
                date_xpath = team_calendar_xpath_map.get(team_id)
                if not date_xpath:
                    raise ValueError(f"No calendar XPath mapping found for team: {team_id}")

                # Retrieve all date elements for this calendar
                date_elements = self.driver.find_elements(By.XPATH, date_xpath)

                # Click the matching date if found
                for date_element in date_elements:
                    if date_element.is_displayed() and date_element.text.strip() == date:
                        date_element.click()
                        break

                # Click OK to confirm
                time.sleep(4)
                self.click_ok().click()

            except Exception:
                # Error handling placeholder
                raise

    def submit_prod(self, assign_team, date):
        """
        Automates:
        1. Selecting team(s).
        2. Picking a date from the calendar.
        3. Submitting the selection.
        Fix: Converts float dates like 30.0 → "30" to match calendar text.
        """
        self.teams_click(assign_team)
        self.logs.info(f"Clicked on {assign_team}")

        # Ensure date is in correct format
        date_str = str(int(date)) if isinstance(date, float) else str(date)

        self.date_click(assign_team, date_str)
        self.logs.info("Selected the date from calendar")

        self.click_submit().click()
        self.logs.info("Clicked on Submit to complete the process")
