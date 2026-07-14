from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage


class AccountPage(BasePage):

    USERNAME_INPUT = (By.ID, "reg_username")
    EMAIL_INPUT = (By.ID, "reg_email")
    PASSWORD_INPUT = (By.ID, "reg_password")
    REGISTER_BUTTON = (By.NAME, "register")
    LOGIN_USERNAME = (By.ID, "username")
    LOGIN_PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.NAME, "login")
    LOGGED_IN_MESSAGE = (By.XPATH, "//*[contains(text(), 'Регистрация завершена')]")

    def open_registration(self):
        super().open("https://pizzeria.skillbox.cc/register/")

    def register(self, username, email, password):
        self.type(*self.USERNAME_INPUT, username)
        self.type(*self.EMAIL_INPUT, email)
        self.type(*self.PASSWORD_INPUT, password)
        self.click(*self.REGISTER_BUTTON)

    def login(self, username, password):
        self.type(*self.LOGIN_USERNAME, username)
        self.type(*self.LOGIN_PASSWORD, password)
        self.click(*self.LOGIN_BUTTON)

    def is_logged_in(self):
        return self.is_displayed(*self.LOGGED_IN_MESSAGE)
