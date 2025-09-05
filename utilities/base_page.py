import pytest
from selenium.webdriver.common.by import By


class BasePage:
    def __init__(self, driver):
        self.driver = driver


    def find(self, by_locator, description=""):
        try:
            return self.driver.find_element(*by_locator)
        except Exception as e:
            pytest.fail(f"Could not find element '{description}': {str(e)}")

    def finds(self, by_locator, description=""):
        elements = self.driver.find_elements(*by_locator)
        if not elements:
            pytest.fail(f"Could not find elements '{description}'")
        return elements

