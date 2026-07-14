from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage


class MenuPage(BasePage):

    DESSERTS_LINK = (By.CSS_SELECTOR, "a[href*='deserts']")
    PRODUCT_ITEMS = (By.CSS_SELECTOR, ".product, .type-product")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".price .amount, .woocommerce-Price-amount")
    ADD_TO_CART = (By.CSS_SELECTOR, "a.add_to_cart_button")

    def open(self):
        super().open("https://pizzeria.skillbox.cc/product-category/menu/")

    def select_desserts(self):
        super().open("https://pizzeria.skillbox.cc/product-category/menu/deserts/")

    def get_desserts_under_price(self, max_price=135):
        items = self.find_all(*self.PRODUCT_ITEMS)
        affordable = []
        for item in items:
            try:
                price_text = item.find_element(*self.PRODUCT_PRICE).text
                price = float(price_text.replace("₽", "").replace("руб", "").replace(",", ".").strip())
                if price <= max_price:
                    affordable.append(item)
            except Exception:
                continue
        return affordable

    def add_to_cart(self, item):
        item.find_element(*self.ADD_TO_CART).click()
