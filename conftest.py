import chromedriver_autoinstaller
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

import data
from pages.main_page import MainPage


@pytest.fixture(scope='function')
def driver():
    chromedriver_autoinstaller.install()
    options = Options()
    options.add_argument('--window-size=1920,1080')
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture(scope='function')
def main_page(driver):
    main_page = MainPage(driver)
    main_page.open_url(url=data.URL)
    return main_page
