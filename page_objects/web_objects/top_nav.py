from selenium.webdriver.common.by import By

from extentions.ui_actions import UiActions
from extentions.verifications import Verifications
from utilities.base_page import BasePage

hotel_form_link = (By.LINK_TEXT, 'Hotel Form')
blog_page_link = (By.LINK_TEXT, 'Blog')
placeholder_link = (By.LINK_TEXT, 'placeholder')

# home_button = (By.CSS_SELECTOR, '[rel = "home"]')


class TopNav(BasePage):
    # home_button = (By.CSS_SELECTOR, '[rel = "home"]')
    page_title = (By.CSS_SELECTOR, 'h1a')

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    def get_hotel_form_link(self):
        return self.driver.find_element(hotel_form_link[0], hotel_form_link[1])

    # def get_page_title(self):
    #     return self.driver.find_element(page_title[0], page_title[1])

    # def get_home_button(self):
    #     return self.driver.find_element(home_button[0], home_button[1])

    def get_placeholder_link(self, page_name):
        return self.driver.find_element(placeholder_link[0], placeholder_link[1].replace('placeholder', str(page_name)))

    def get_blog_page_link(self):
        return self.driver.find_element(blog_page_link[0], blog_page_link[1])

    def verify_top_title(self):
        Verifications.verify_soft_assert_equals(UiActions.get_text(self.find(self.page_title, "Page Title")),
                                               "Omri's Travel Blog")



