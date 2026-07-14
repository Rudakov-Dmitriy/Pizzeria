from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage


class CartPage(BasePage):

    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item, .woocommerce-cart-form__cart-item")
    QUANTITY_INPUT = (By.CSS_SELECTOR, "input.qty")
    UPDATE_BUTTON = (By.NAME, "update_cart")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "a.remove")
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, "a.checkout-button")
    PROMO_INPUT = (By.ID, "coupon_code")
    APPLY_PROMO_BUTTON = (By.NAME, "apply_coupon")
    TOTAL_PRICE = (By.CSS_SELECTOR, ".order-total .amount, tr.order-total .amount")

    def open(self):
        super().open("https://pizzeria.skillbox.cc/cart/")

    def get_items_count(self):
        return len(self.find_all(*self.CART_ITEMS))

    def update_quantity(self, index=0, quantity=2):
        inputs = self.find_all(*self.QUANTITY_INPUT)
        inputs[index].clear()
        inputs[index].send_keys(str(quantity))

    def click_update(self):
        self.click(*self.UPDATE_BUTTON)

    def remove_item(self, index=0):
        remove_buttons = self.find_all(*self.REMOVE_BUTTON)
        remove_buttons[index].click()

    def proceed_to_checkout(self):
        self.click(*self.CHECKOUT_BUTTON)

    def apply_promo_code(self, code):
        self.type(*self.PROMO_INPUT, code)
        self.click(*self.APPLY_PROMO_BUTTON)

    def get_total_price(self):
        return self.get_text(*self.TOTAL_PRICE)
