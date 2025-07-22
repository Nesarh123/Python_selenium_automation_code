import os
import time
import pytest
import re

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService

from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService

from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.service import Service as EdgeService

# ----------------------------
# Pytest Command Line Option
# ----------------------------
def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")

# ----------------------------
# Browser fixture
# ----------------------------
@pytest.fixture(scope="class", autouse=True)
def browser(request):
    return request.config.getoption("--browser")

# ----------------------------
# WebDriver Setup Fixture
# ----------------------------
@pytest.fixture(scope="class")
def setup(request, browser):
    global driver

    if browser.lower() == "chrome":
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    elif browser.lower() == "firefox":
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
    elif browser.lower() == "edge":
        driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
    else:
        raise ValueError("Invalid browser option.")

    driver.get("https://dev-os.rubick.ai/orders")
    driver.maximize_window()
    time.sleep(5)

    request.cls.driver = driver
    request.config._driver = driver  # store driver in config for hook access

    yield
    driver.quit()

# ----------------------------
# Screenshot Hook for pytest-html
# ----------------------------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])
    if report.when == 'call':
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail) :
            report_directory = os.path.dirname(item.config.option.htmlpath)
            file_name = report.nodeid.replace("::", "_").replace(":", "_").replace("/", "_") + ".png"
            destination_file = os.path.join(report_directory, file_name)
            driver.save_screenshot(destination_file)
            if file_name:
                html = '<div><img src="{}" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>'.format(file_name)
                extra.append(pytest_html.extras.html(html))
        report.extras = extra
# ----------------------------
# Custom HTML report title
# ----------------------------
def pytest_html_report_title(report):
    report.title = "Rubick_Flow_Report"