from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME = (By.CSS_SELECTOR, "input[name='billing_first_name'], input#billing_first_name")
    LAST_NAME = (By.CSS_SELECTOR, "input[name='billing_last_name'], input#billing_last_name")
    ADDRESS = (By.CSS_SELECTOR, "input[name='billing_address_1'], input#billing_address_1")
    CITY = (By.CSS_SELECTOR, "input[name='billing_city'], input#billing_city")
    STATE = (By.CSS_SELECTOR, "input[name='billing_state'], input#billing_state")
    POSTCODE = (By.CSS_SELECTOR, "input[name='billing_postcode'], input#billing_postcode")
    PHONE = (By.CSS_SELECTOR, "input[name='billing_phone'], input#billing_phone")
    EMAIL = (By.CSS_SELECTOR, "input[name='billing_email'], input#billing_email")
    ORDER_DATE = (By.CSS_SELECTOR, "input[name='order_date'], input#order_date")
    CASH_ON_DELIVERY = (By.XPATH, "//*[contains(text(), 'Оплата при доставке') or contains(text(), 'Наложенный платёж')]")
    CONFIRM_BUTTON = (By.ID, "place_order")
    ORDER_CONFIRMATION = (By.CSS_SELECTOR, ".order-confirmation, .success, [class*='thank']")
    ORDER_TOTAL = (By.CSS_SELECTOR, ".order-total, [class*='total']")

    def fill_billing_details(self, first_name, last_name, address, city, state, postcode, phone, email):
        self.type(*self.FIRST_NAME, first_name)
        self.type(*self.LAST_NAME, last_name)
        self.type(*self.ADDRESS, address)
        self.type(*self.CITY, city)
        self.type(*self.STATE, state)
        self.type(*self.POSTCODE, postcode)
        self.type(*self.PHONE, phone)
        self.type(*self.EMAIL, email)

    def select_cash_on_delivery(self):
        self.click(*self.CASH_ON_DELIVERY)

    def confirm_order(self):
        self.click(*self.CONFIRM_BUTTON)

    def get_confirmation_message(self):
        return self.get_text(*self.ORDER_CONFIRMATION)

    def get_order_total(self):
        return self.get_text(*self.ORDER_TOTAL)
