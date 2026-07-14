from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage


class PizzaPage(BasePage):

    PIZZA_TITLE = (By.CSS_SELECTOR, ".product_title, h1")
    ADD_TO_CART = (By.CSS_SELECTOR, "button.single_add_to_cart_button")
    CHEESE_BORDER = (By.XPATH, "//*[contains(text(), 'Сырный')]")
    SAUSAGE_BORDER = (By.XPATH, "//*[contains(text(), 'Колбасный')]")

    def get_title(self):
        return self.get_text(*self.PIZZA_TITLE)

    def select_cheese_border(self):
        self.click(*self.CHEESE_BORDER)

    def select_sausage_border(self):
        self.click(*self.SAUSAGE_BORDER)

    def add_to_cart(self):
        self.click(*self.ADD_TO_CART)
