from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains
import time


class MainPage(BasePage):

    SLIDER_SECTION = (By.CSS_SELECTOR, ".prod1-slider")
    SLIDER_ITEMS = (By.CSS_SELECTOR, ".new-prod-slide li.slick-slide")
    SLIDER_ACTIVE_ITEMS = (By.CSS_SELECTOR, ".new-prod-slide li.slick-active")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "a.add_to_cart_button")
    SLIDER_NEXT = (By.CSS_SELECTOR, "a.slick-next")
    SLIDER_PREV = (By.CSS_SELECTOR, "a.slick-prev")
    PIZZA_LINK = (By.CSS_SELECTOR, ".item-img a[href*='product']")
    CART_LINK = (By.CSS_SELECTOR, "a[href*='cart']")
    MENU_LINK = (By.CSS_SELECTOR, "a[href*='menu']")

    def open(self):
        super().open("https://pizzeria.skillbox.cc")

    def is_slider_displayed(self):
        return self.is_displayed(*self.SLIDER_SECTION)

    def add_pizza_to_cart_by_index(self, index=0):
        items = self.find_all(*self.SLIDER_ACTIVE_ITEMS)
        button = items[index].find_element(*self.ADD_TO_CART_BUTTON)
        button.click()
        time.sleep(2)

    def click_pizza_image(self, index=0):
        items = self.find_all(*self.SLIDER_ACTIVE_ITEMS)
        link = items[index].find_element(*self.PIZZA_LINK)
        link.click()
        time.sleep(2)

    def slide_next(self):
        slider = self.find(*self.SLIDER_SECTION)
        ActionChains(self.driver).move_to_element(slider).perform()
        time.sleep(0.5)
        self.click(*self.SLIDER_NEXT)
        time.sleep(1)

    def slide_prev(self):
        slider = self.find(*self.SLIDER_SECTION)
        ActionChains(self.driver).move_to_element(slider).perform()
        time.sleep(0.5)
        self.click(*self.SLIDER_PREV)
        time.sleep(1)

    def go_to_cart(self):
        self.click(*self.CART_LINK)

    def go_to_menu(self):
        self.click(*self.MENU_LINK)
