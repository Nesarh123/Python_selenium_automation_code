# Importing required modules
import time
import logging
from selenium.webdriver.common.by import By
from Flow.Bases.Base_class import baseclass
from Flow.Utilities.Utils import utils


# Handles file upload (SKU template) and submission process on the form
class UploadFile(baseclass):
    # Initialize logger with INFO level
    logs = utils.logger(loglevel=logging.INFO)

    # Constructor: store driver instance and initialize baseclass
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # ---------- LOCATORS ----------
    upload_file = "(//input[@type = 'file' and @name = 'file'])[3]"  # Third file input on the page
    submit = "//button[@type='submit']"  # Submit button for file upload
    download_file = "//span[normalize-space()='Download Sample SKU Editor Template']"  # Download link for sample template

    # ---------- WAIT METHODS ----------
    def click_download_file(self):
        return self.wait_for_clickability_of_element(By.XPATH, self.download_file)

    def click_upload_file(self):
        """Wait until file input field is present in the DOM"""
        return self.wait_for_presence_of_element(By.XPATH, self.upload_file)

    def click_submit(self):
        """Wait until submit button becomes clickable"""
        return self.wait_for_clickability_of_element(By.XPATH, self.submit)

    # ---------- ACTION METHODS ----------
    def download_click(self):
        """Click the sample file download link"""
        self.click_download_file().click()
        self.logs.info("File downloaded")

    def send_upload_file(self, project_type):
        """
        Uploads a file based on the project type.
        - Cataloging → 'sku-template.xlsx'
        - Content → 'TASK-BULK-UPLOAD-TEMPLATE.xlsx'
        """
        file_input = self.click_upload_file()
        self.driver.execute_script("arguments[0].scrollIntoView(true);", file_input)

        if project_type.lower() == "cataloging":
            file_input.send_keys(r"C:\Users\Admin\Downloads\sku-template.xlsx")
        elif project_type.lower() == "content":
            file_input.send_keys(r"C:\Users\Admin\Downloads\TASK-BULK-UPLOAD-TEMPLATE.xlsx")
        else:
            raise ValueError(f"Unsupported project type: {project_type}")

        self.logs.info("File uploaded")

    def submit_click(self):
        """Click the submit button to complete upload"""
        self.click_submit().click()
        self.logs.info("File submitted")

    # ---------- HIGH-LEVEL METHOD ----------
    def uploadfile(self, project_type):
        """
        Complete file upload flow:
        1. Download sample file
        2. Upload appropriate file
        3. Submit the upload
        """
        self.download_click()
        time.sleep(5)
        self.send_upload_file(project_type)
        self.submit_click()