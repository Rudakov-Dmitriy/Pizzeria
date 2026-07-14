from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage


class BonusPage(BasePage):

    NAME_INPUT = (By.ID, "bonus_username")
    PHONE_INPUT = (By.ID, "bonus_phone")
    SUBMIT_BUTTON = (By.NAME, "bonus")
    SUCCESS_MESSAGE = (By.XPATH, "//*[contains(text(), 'успешно') or contains(text(), 'активирована') or contains(text(), 'бонус')]")

    def open(self):
        super().open("https://pizzeria.skillbox.cc/bonus/")

    def fill_form(self, name, phone):
        self.type(*self.NAME_INPUT, name)
        self.type(*self.PHONE_INPUT, phone)

    def submit(self):
        self.click(*self.SUBMIT_BUTTON)

    def is_success(self):
        try:
            alert = self.driver.switch_to.alert
            text = alert.text
            alert.accept()
            return "отправлена" in text.lower() or "оформления" in text.lower()
        except Exception:
            return False
