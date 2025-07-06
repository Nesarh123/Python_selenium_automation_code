import logging
import inspect
import os

from openpyxl import load_workbook

class utils:
    @staticmethod
    def logger(loglevel=logging.DEBUG):
        """
        Creates and returns a logger instance with the given log level.
        Logs are saved to 'Logs/Logs.log' relative to the current script's directory.
        """

        # Get logger name from calling function
        log_name = inspect.stack()[1][3]
        logger = logging.getLogger(log_name)
        logger.setLevel(loglevel)

        # Create 'Logs' directory relative to this file's location
        current_dir = os.path.dirname(os.path.abspath(__file__))
        log_dir = os.path.join(current_dir, "..", "Logs")
        os.makedirs(log_dir, exist_ok=True)

        # Create log file path
        log_file_path = os.path.join(log_dir, "Logs.log")

        # Create file handler with formatter
        fh = logging.FileHandler(log_file_path, mode='w')
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)

        # Add handler only once
        if not logger.hasHandlers():
            logger.addHandler(fh)

        return logger

    @staticmethod
    def read_xlsx(file_name, sheet):
        """
        Reads an Excel sheet and returns data from all rows except the header row.

        Args:
            file_name (str): Full path to the Excel (.xlsx) file.
            sheet (str): Name of the sheet to read.

        Returns:
            datalist (list of lists): Row-wise data from Excel sheet.
        """
        datalist = []  # To store data rows
        try:
            # Load workbook and access specified sheet
            wb = load_workbook(filename=file_name)
            sh = wb[sheet]

            row_ct = sh.max_row
            col_ct = sh.max_column

            # Loop from second row to skip headers
            for i in range(2, row_ct + 1):
                row = []
                for j in range(1, col_ct + 1):
                    row.append(sh.cell(row=i, column=j).value)
                datalist.append(row)

            return datalist

        except Exception as ex:
            logging.error(f"Error while reading Excel file: {ex}")
            return []  # Return empty list on failure

    @staticmethod
    def get_test_data(sheet_name="Sheet1", file_name="Test_data.xlsx"):
        """
        Builds a portable path and loads Excel test data from the Testdata folder.

        Args:
            sheet_name (str): Name of the Excel sheet.
            file_name (str): Excel file name in the Testdata folder.

        Returns:
            list: List of test data rows (excluding header).
        """
        current_dir = os.path.dirname(os.path.abspath(__file__))  # e.g., Flow/Utilities
        excel_path = os.path.normpath(os.path.join(current_dir, "..", "Testdata", file_name))
        return utils.read_xlsx(excel_path, sheet_name)

    @staticmethod
    def get_upload_file_path_by_name(file_name):
        """
        Returns the full path to a given filename inside the Testdata directory.
        Args:
            file_name (str): Name of the file (e.g., 'sku-template.xlsx')
        Returns:
            str: Absolute file path
        """
        current_dir = os.path.dirname(os.path.abspath(__file__))
        testdata_path = os.path.normpath(os.path.join(current_dir, "..", "Testdata"))
        file_path = os.path.join(testdata_path, file_name)
        return file_path
