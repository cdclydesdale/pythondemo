import os

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def chrome_driver():
    print("Loading Chrome browser")
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    if os.getenv("CI") == "true":
        options.add_argument("--headless=new")
    driver = webdriver.Chrome(service=service, options=options)
    try:
        driver.maximize_window()
        yield driver
    finally:
        print("Quit Browser")
        driver.quit()

@allure.tag("browser", "chrome")
@pytest.mark.browser(type="chrome") 
def test_app1(chrome_driver):
    chrome_driver.get("https://www.google.com")
    print("Hello from test_app1")

@allure.tag("browser", "chrome")
@pytest.mark.browser(type="chrome")
def test_app2(chrome_driver):
    chrome_driver.get("https://www.gmail.com")
    print("Hello from test_app2")


@allure.tag("browser", "chrome")
@pytest.mark.browser(type="chrome")
def test_app3(chrome_driver):
    chrome_driver.get("https://www.github.com")
    print("Hello from test_app3")

