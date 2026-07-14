import time
import random
import allure
import pytest
from src.pages.main_page import MainPage
from src.pages.pizza_page import PizzaPage
from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage
from src.pages.account_page import AccountPage
from src.pages.menu_page import MenuPage
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


@allure.suite("Основной флоу клиента")
@pytest.mark.usefixtures("browser")
class TestMainFlow:

    @allure.title("Проверка отображения слайдера на главной странице")
    def test_slider_displayed(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        assert main_page.is_slider_displayed(), "Слайдер не отображается"
        logger.info("Слайдер отображается")

    @allure.title("Переключение слайдера вправо")
    def test_slide_next(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.slide_next()
        logger.info("Слайдер переключён вправо")

    @allure.title("Переключение слайдера влево")
    def test_slide_prev(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.slide_next()
        time.sleep(1)
        main_page.slide_prev()
        logger.info("Слайдер переключён влево")

    @allure.title("Добавление пиццы в корзину через кнопку «В корзину»")
    def test_add_pizza_to_cart_from_slider(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.add_pizza_to_cart_by_index(0)
        logger.info("Пицца добавлена в корзину")

    @allure.title("Переход к описанию пиццы по клику на картинку")
    def test_open_pizza_details(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.click_pizza_image(0)
        pizza_page = PizzaPage(browser)
        title = pizza_page.get_title()
        assert len(title) > 0, "Не отобразилось название пиццы"
        logger.info(f"Открыта пицца: {title}")

    @allure.title("Добавление пиццы с дополнительной опцией (сырный борт)")
    def test_add_pizza_with_cheese_border(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.click_pizza_image(0)
        pizza_page = PizzaPage(browser)
        try:
            pizza_page.select_cheese_border()
            logger.info("Выбран сырный борт")
        except Exception:
            logger.info("Сырный борт недоступен")
        pizza_page.add_to_cart()
        logger.info("Пицца с опциями добавлена в корзину")

    @allure.title("Проверка корзины — отображение товаров")
    def test_cart_has_items(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.add_pizza_to_cart_by_index(0)
        main_page.go_to_cart()
        time.sleep(2)
        cart_page = CartPage(browser)
        count = cart_page.get_items_count()
        assert count > 0, "Корзина пуста"
        logger.info(f"Товаров в корзине: {count}")

    @allure.title("Обновление количества товара в корзине")
    def test_update_quantity_in_cart(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.add_pizza_to_cart_by_index(0)
        main_page.go_to_cart()
        time.sleep(2)
        cart_page = CartPage(browser)
        cart_page.update_quantity(0, 2)
        cart_page.click_update()
        logger.info("Количество обновлено")

    @allure.title("Удаление товара из корзины")
    def test_remove_item_from_cart(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.add_pizza_to_cart_by_index(0)
        main_page.go_to_cart()
        time.sleep(2)
        cart_page = CartPage(browser)
        initial_count = cart_page.get_items_count()
        cart_page.remove_item(0)
        time.sleep(2)
        final_count = cart_page.get_items_count()
        assert final_count < initial_count, "Товар не удалился"
        logger.info("Товар удалён из корзины")

    @allure.title("Переход в меню и выбор десертов до 135 рублей")
    def test_filter_desserts_under_135(self, browser):
        menu_page = MenuPage(browser)
        menu_page.select_desserts()
        time.sleep(2)
        desserts = menu_page.get_desserts_under_price(135)
        logger.info(f"Найдено десертов до 135 руб: {len(desserts)}")

    @allure.title("Регистрация нового пользователя")
    def test_registration(self, browser):
        account_page = AccountPage(browser)
        account_page.open_registration()
        time.sleep(2)
        suffix = random.randint(100, 999)
        account_page.register(f"andrey{suffix}", f"andrey{suffix}@test.com", "TestPass123!")
        time.sleep(3)
        assert account_page.is_logged_in(), "Регистрация не прошла"
        logger.info("Пользователь зарегистрирован")

    @allure.title("Оформление заказа с авторизацией")
    def test_checkout_with_login(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.add_pizza_to_cart_by_index(0)
        main_page.go_to_cart()
        time.sleep(2)

        cart_page = CartPage(browser)
        cart_page.proceed_to_checkout()
        time.sleep(3)

        if "my-account" in browser.current_url or "login" in browser.current_url:
            account_page = AccountPage(browser)
            account_page.login("andrey_test", "TestPass123!")
            time.sleep(3)
            browser.get("https://pizzeria.skillbox.cc/cart/")
            time.sleep(2)
            cart_page.proceed_to_checkout()
            time.sleep(3)

        checkout_page = CheckoutPage(browser)
        checkout_page.fill_billing_details(
            "Андрей", "Тестов", "ул. Тестовая, 1", "Москва", "Москва", "123456", "89991234567", "andrey@test.com"
        )
        checkout_page.select_cash_on_delivery()
        time.sleep(2)
        checkout_page.confirm_order()
        time.sleep(3)
        logger.info("Заказ оформлен")
