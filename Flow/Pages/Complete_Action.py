# Import necessary modules
import logging
import time

from Flow.Pages.Submit_For_Production import submit
from selenium.webdriver.common.by import By
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils

class Complete_Using_Grid_View(baseclass):
    # Logger instance for tracking execution
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: initializes the WebDriver and base class
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # ----- XPATH LOCATORS -----
    # Elements used during final completion stage
    edit = "//span[normalize-space()='Edit SKUs']"  # Button to initiate SKU editing
    grid_view = "//div[@class='toolbar-wrapper show-scrollbar']//button[2]"
    left_bar = "//div[@class='bar completed-bar-active left-bar']"  # First element of the stage bar element
    middle_bar = "//div[@class='bar middle-bar completed-bar-active']"  # Second element of the stage bar element
    right_bar = "//div[@class='bar right-bar completed-bar-active']"  # Third element of the stage bar element
    submit_anyway = "//button[@type='submit']"
    back_button = "(//div[@class='single-sku-editor-footer-prev-next']//*[name()='svg'])[1]"
    submit_button = "//button[@type = 'button']//span[text() = 'Approve']"
    success_message = "//div[@class = 'description-success']"  # Message shown after successful submission
    list_view = "//div[5]//button[1]"
    completed_text = "//div[contains(text(),'Completed')]" #Text shown after clicking the submit button

    # ----- WAIT METHODS -----
    # Ensure elements are ready for interaction before proceeding

    def wait_edit(self):
        """Waits until the 'Edit SKUs' button is clickable"""
        self.wait_for_clickability_of_element(By.XPATH, self.edit)

    def wait_grid_view(self):
        """Waits until the 'Grid View' button is clickable"""
        self.wait_for_clickability_of_element(By.XPATH, self.grid_view)

    def wait_left_bar(self):
        """Waits until the 'left bar' button is present"""
        self.wait_for_clickability_of_element(By.XPATH, self.left_bar)

    def wait_middle_bar(self):
        """Waits until the 'middle bar' button is present"""
        self.wait_for_clickability_of_element(By.XPATH, self.middle_bar)

    def wait_right_bar(self):
        """Waits until the 'right bar' button is present"""
        self.wait_for_clickability_of_element(By.XPATH, self.right_bar)

    def wait_submit_anyway(self):
        """Waits until the 'sumit anyway' button is present"""
        self.wait_for_clickability_of_element(By.XPATH, self.submit_anyway)

    def wait_back_button(self):
        """Waits until the 'Back' button is present"""
        self.wait_for_clickability_of_element(By.XPATH, self.back_button)

    def wait_submit_button(self):
        """Waits until the 'submit button' button is present"""
        self.wait_for_clickability_of_element(By.XPATH, self.submit_button)

    def wait_success_message(self):
        """Waits until the 'success message' button is present"""
        self.wait_for_clickability_of_element(By.XPATH, self.success_message)

    def wait_list_view(self):
        """Waits until the 'List View' button is present"""
        self.wait_for_clickability_of_element(By.XPATH, self.list_view)

    def wait_completed_text(self):
        """Waits until the 'Completed text' button is present"""
        self.wait_for_visibility_of_element(By.XPATH, self.completed_text)

    # ----- GETTER METHODS -----
    # Return the actual WebElement to interact with it

    def get_edit(self):
        """Returns the 'Edit SKUs' button WebElement"""
        return self.driver.find_element(By.XPATH, self.edit)

    def get_grid_view(self):
        """Returns the 'Grid View' button WebElement"""
        return self.driver.find_element(By.XPATH, self.grid_view)

    def get_left_bar(self):
        """Returns the 'left bar' button WebElement"""
        return self.driver.find_element(By.XPATH, self.left_bar)

    def get_middle_bar(self):
        """Returns the 'middle bar' button WebElement"""
        return self.driver.find_element(By.XPATH, self.middle_bar)

    def get_right_bar(self):
        """Returns the 'right bar' button WebElement"""
        return self.driver.find_element(By.XPATH, self.right_bar)

    def get_submit_anyway(self):
        """Returns the 'sumit anyway' button WebElement"""
        return self.driver.find_element(By.XPATH, self.submit_anyway)

    def get_back_button(self):
        """Returns the 'Back' button WebElement"""
        return self.driver.find_element(By.XPATH, self.back_button)

    def get_submit_button(self):
        """Returns the 'submit button' button WebElement"""
        return self.driver.find_element(By.XPATH, self.submit_button)

    def get_success_message(self):
        """Returns the 'success message' button WebElement"""
        return self.driver.find_element(By.XPATH, self.success_message)

    def get_list_view(self):
        """Returns the 'List View' button WebElement"""
        return self.driver.find_element(By.XPATH, self.list_view)

    def get_completed_text(self):
        """Returns the 'Completed text' message is visible"""
        return self.driver.find_element(By.XPATH, self.completed_text)

    # ----- ACTION METHOD -----
    def click_edit_sku(self):
        self.wait_edit()
        self.get_edit().click()
        self.logs.info("Edit Button Clicked")

    def click_grid_view(self):
        self.wait_grid_view()
        self.get_grid_view().click()
        self.logs.info("Grid View Clicked")

    def click_submit_anyway_button(self):
        self.wait_submit_anyway()
        if self.get_submit_anyway().is_displayed():
            self.get_submit_anyway().click()
        self.logs.info("Submit Anyway Button Clicked")

    def perform_submission(self):
        """Clicks the submit button"""
        self.wait_submit_button()
        self.get_submit_button().click()
        self.logs.info("Submit Button Clicked")

    def click_back_button(self):
        """Clicks on back button"""
        self.wait_back_button()
        self.get_back_button().click()
        self.logs.info("Back Button Clicked")

    def handle_stages(self):
        stages = [
            {
                "name": "left",
                "is_done": lambda: self.get_left_bar().is_displayed(),
                "wait": self.wait_left_bar,
                "log": "AM has assigned the task to the cataloger"
            },
            {
                "name": "middle",
                "is_done": lambda: self.get_middle_bar().is_displayed(),
                "wait": self.wait_middle_bar,
                "log": "Cataloger has completed the task and clicked on submit button"
            },
            {
                "name": "right",
                "is_done": lambda: self.get_right_bar().is_displayed(),
                "wait": self.wait_right_bar,
                "log": "AM has approved the task"
            }
        ]

        stages_to_submit = []

        # Collect stages that are not yet done (not visible)
        for stage in stages:
            try:
                if not stage["is_done"]():
                    stages_to_submit.append(stage)
            except Exception as e:
                self.logs.error(f"Error while checking stage '{stage['name']}': {str(e)}")
                raise

        # If all stages are done, just return (continue with next flow)
        if not stages_to_submit:
            self.logs.info("All stages already completed. Skipping submission.")
            return

        # Submit for remaining stages
        for stage in stages_to_submit:
            try:
                stage["wait"]()
                self.perform_submission()
                self.click_submit_anyway_button()
                self.click_back_button()
                self.logs.info(f"Completed stage: {stage['log']}")
            except Exception as e:
                self.logs.error(f"Stage failed: {stage['log']} | Error: {str(e)}")
                raise

    def click_list_view(self):
        self.wait_list_view()
        self.get_list_view().click()
        self.logs.info("List View Clicked")

    def completed_grid_view(self):
        """
        Completes the SKU task by:
        1. Clicking 'Edit SKUs'
        2. Clicking on grid view button
        3. Looping through each stage (AM -> Cataloger -> AM) and performing submission
        4. Verifying task completion
        5. Clicking on list view button
        6. Verifying success message
        """

        # Step 1: Edit SKUs
        self.click_edit_sku()

        # Step 2: Click on grid view
        self.click_grid_view()

        # Step 3: Handle all 3 stages in order
        self.handle_stages()

        # Step 4: Assert task completion
        assert self.get_success_message().is_displayed()

        # Step 5: Click on list view
        self.click_list_view()

        # Step 6: Assert Completed Message
        assert self.get_completed_text().is_displayed()


# Complete class handles the final stage of SKU processing where SKUs are reviewed and submitted.
class Complete_Using_List_View(baseclass):
    # Logger instance for tracking execution
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: initializes the WebDriver and base class
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # ----- XPATH LOCATORS -----
    # Elements used during final completion stage
    edit = "//span[normalize-space()='Edit SKUs']"  # Button to initiate SKU editing
    visible_columns = "//div[@class='ant-select-selection-overflow']"
    quantity = "//span[normalize-space()='Quantity']"
    left_bar = "//div[@class='bar completed-bar-active left-bar']" # First element of the stage bar element
    middle_bar = "//div[@class='bar middle-bar completed-bar-active']" # Second element of the stage bar element
    right_bar = "//div[@class='bar right-bar completed-bar-active']" # Third element of the stage bar element
    submit_button = "//span[normalize-space() = 'check_circle']"
    completed_text = "//div[contains(text(),'Completed')]" #Text shown after clicking the submit button
    success_message = "//div[@class = 'description-success']"  # Message shown after successful submission


    # ----- WAIT METHODS -----
    # Ensure elements are ready for interaction before proceeding

    def wait_edit(self):
        """Waits until the 'Edit SKUs' button is clickable"""
        self.wait_for_clickability_of_element(By.XPATH, self.edit)

    def wait_visible_columns(self):
        """Waits until the 'visible columns' button is clickable"""
        self.wait_for_clickability_of_element(By.XPATH, self.visible_columns)

    def wait_quantity(self):
        """Waits until the 'body garment' button is clickable"""
        self.wait_for_clickability_of_element(By.XPATH, self.quantity)

    def wait_left_bar(self):
        """Waits until the 'left bar' button is present"""
        self.wait_for_visibility_of_element(By.XPATH, self.left_bar)

    def wait_middle_bar(self):
        """Waits until the 'middle bar' button is present"""
        self.wait_for_visibility_of_element(By.XPATH, self.middle_bar)

    def wait_right_bar(self):
        """Waits until the 'right bar' button is present"""
        self.wait_for_visibility_of_element(By.XPATH, self.right_bar)

    def wait_submit_button(self):
        """Waits until the 'Submit' icon is present in the DOM"""
        self.wait_for_presence_of_element(By.XPATH, self.submit_button)

    def wait_success_message(self):
        """Waits until the success message is visible after submission"""
        self.wait_for_visibility_of_element(By.XPATH, self.success_message)


    # ----- GETTER METHODS -----
    # Return the actual WebElement to interact with it

    def get_edit(self):
        """Returns the 'Edit SKUs' button WebElement"""
        return self.driver.find_element(By.XPATH, self.edit)

    def get_visible_columns(self):
        """Returns the 'visible columns' button WebElement"""
        return self.driver.find_element(By.XPATH, self.visible_columns)

    def get_quantity(self):
        """Returns the 'body garment' button WebElement"""
        return self.driver.find_element(By.XPATH, self.quantity)

    def get_left_stage_bar(self):
        """Returns the 'Left Stage Bar' button WebElement"""
        return self.driver.find_element(By.XPATH, self.left_bar)

    def get_middle_bar(self):
        """Returns the 'Middle Stage Bar' button WebElement"""
        return self.driver.find_element(By.XPATH, self.middle_bar)

    def get_right_stage_bar(self):
        """Returns the 'Right Stage Bar' button WebElement"""
        return self.driver.find_element(By.XPATH, self.right_bar)

    def get_submit_button(self):
        """Returns the 'Submit' button WebElement"""
        return self.driver.find_element(By.XPATH, self.submit_button)

    def get_complete_text(self):
        """Returns the 'Complete Text' message WebElement"""
        return self.driver.find_element(By.XPATH, self.completed_text)


    def get_success_message(self):
        """Returns the success message WebElement"""
        return self.driver.find_element(By.XPATH, self.success_message)


    # ----- ACTION METHOD -----
    def click_edit_sku(self):
        self.wait_edit()
        self.get_edit().click()
        self.logs.info("Edit Button Clicked")

    def click_visible_columns(self):
        self.wait_visible_columns()
        self.get_visible_columns().click()
        self.logs.info("Visible Columns Clicked")

    def click_quantity(self):
        self.wait_quantity()
        self.get_quantity().click()
        self.logs.info("Quantity Clicked")

    def perform_submission(self):
        """Clicks the submit button"""
        self.wait_submit_button()
        self.get_submit_button().click()
        self.logs.info("Submit Button Clicked")

    def completed_list_view(self):
        """
        Completes the SKU task by:
        1. Clicking 'Edit SKUs'
        2. Clicking on visible columns button
        3. Clicking on body garment button
        4. Looping through each stage (AM -> Cataloger -> AM) and performing submission
        5. Verifying task completion and success message
        """

        # Step 1: Edit SKUs
        self.click_edit_sku()

        # Step 2: Click on visible column
        self.click_visible_columns()

        # Step 3: Click on body garment
        self.click_quantity()

        # Step 4: Handle all 3 stages in order
        stages = [
            {"wait": self.wait_left_bar, "get": self.get_left_stage_bar,
             "log": "AM has assigned the task to the cataloger"},
            {"wait": self.wait_middle_bar, "get": self.get_middle_bar,
             "log": "Cataloger has completed the task and clicked on submit button"},
            {"wait": self.wait_right_bar, "get": self.get_right_stage_bar, "log": "AM has approved the task"},
        ]

        for stage in stages:
            try:
                stage["wait"]()  # Wait for stage element
                stage["get"]()  # Get stage element (or click inside if needed)
                self.perform_submission()  # Perform submission action
                self.logs.info(stage["log"])  # Log the stage step
            except Exception as e:
                self.logs.error(f"Stage failed: {stage['log']} | Error: {str(e)}")
                raise

        # Step 5: Verify task completion and success confirmation
        assert self.get_complete_text().is_displayed()
        self.logs.info("The task is completed")

        self.wait_success_message()
        assert self.get_success_message().is_displayed()
        self.logs.info("Success Message Displayed")