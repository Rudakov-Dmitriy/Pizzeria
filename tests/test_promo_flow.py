import time
import random
import allure
import pytest
from src.pages.main_page import MainPage
from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage
from src.pages.account_page import AccountPage
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


@allure.suite("Флоу с промокодом")
@pytest.mark.usefixtures("browser")
class TestPromoFlow:

    @allure.title("Сценарий №1: Применение промокода GIVEMEHALYAVA — скидка 10%")
    def test_promo_code_valid(self, browser):
        cart_page = CartPage(browser)
        cart_page.open()
        while cart_page.get_items_count() > 0:
            cart_page.remove_item(0)
            time.sleep(1)

        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.add_pizza_to_cart_by_index(0)
        main_page.go_to_cart()
        time.sleep(2)

        total_before = cart_page.get_total_price()
        logger.info(f"Сумма до промокода: {total_before}")

        cart_page.apply_promo_code("GIVEMEHALYAVA")
        time.sleep(3)

        total_after = cart_page.get_total_price()
        logger.info(f"Сумма после промокода: {total_after}")

        assert total_before != total_after, "Сумма не изменилась"
        logger.info("✅ Промокод GIVEMEHALYAVA применён успешно")

    @allure.title("Сценарий №2: Применение невалидного промокода DC120")
    def test_promo_code_invalid(self, browser):
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.add_pizza_to_cart_by_index(0)
        main_page.go_to_cart()
        time.sleep(2)

        cart_page = CartPage(browser)
        total_before = cart_page.get_total_price()
        logger.info(f"Сумма до промокода: {total_before}")

        cart_page.apply_promo_code("DC120")
        time.sleep(3)

        total_after = cart_page.get_total_price()
        logger.info(f"Сумма после попытки: {total_after}")

        assert total_before == total_after, "Сумма изменилась, хотя промокод невалидный"
        logger.info("✅ Невалидный промокод DC120 не применился")

    @allure.title("Сценарий №3: Блокировка запроса валидации промокода")
    def test_promo_code_server_error(self, browser):
        cart_page = CartPage(browser)
        cart_page.open()
        while cart_page.get_items_count() > 0:
            cart_page.remove_item(0)
            time.sleep(1)

        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.add_pizza_to_cart_by_index(0)
        main_page.go_to_cart()
        time.sleep(2)

        total_before = cart_page.get_total_price()
        logger.info(f"Сумма до промокода: {total_before}")

        browser.execute_cdp_cmd("Network.enable", {})
        browser.execute_cdp_cmd("Network.setBlockedURLs", {
            "urls": ["*apply_coupon*", "*coupon*"]
        })

        cart_page.apply_promo_code("GIVEMEHALYAVA")
        time.sleep(3)

        total_after = cart_page.get_total_price()
        logger.info(f"Сумма после попытки: {total_after}")

        # Снять блокировку
        browser.execute_cdp_cmd("Network.setBlockedURLs", {"urls": []})

        assert total_before == total_after, "Сумма изменилась, хотя запрос был заблокирован"
        logger.info("✅ Промокод не применился при недоступности сервера")

    @allure.title("Сценарий №4: Промокод GIVEMEHALYAVA действует только один раз")
    def test_promo_code_single_use(self, browser):
        # Снять блокировку и предыдущий купон
        browser.execute_cdp_cmd("Network.setBlockedURLs", {"urls": []})
        browser.get("https://pizzeria.skillbox.cc/cart/?remove_coupon=givemehalyava")
        time.sleep(2)

        # Регистрация нового пользователя
        account_page = AccountPage(browser)
        account_page.open_registration()
        time.sleep(2)
        suffix = random.randint(100, 999)
        username = f"promo{suffix}"
        account_page.register(username, f"{username}@test.com", "TestPass123!")
        time.sleep(3)
        logger.info(f"Зарегистрирован пользователь: {username}")

        # Очистить корзину
        cart_page = CartPage(browser)
        cart_page.open()
        while cart_page.get_items_count() > 0:
            cart_page.remove_item(0)
            time.sleep(1)

        # Первый заказ — применить промокод
        main_page = MainPage(browser)
        main_page.open()
        time.sleep(2)
        main_page.add_pizza_to_cart_by_index(0)
        main_page.go_to_cart()
        time.sleep(2)

        total_before_first = cart_page.get_total_price()
        logger.info(f"Сумма до промокода (заказ 1): {total_before_first}")

        cart_page.apply_promo_code("GIVEMEHALYAVA")
        time.sleep(3)

        total_after_first = cart_page.get_total_price()
        logger.info(f"Сумма после промокода (заказ 1): {total_after_first}")

        assert total_before_first != total_after_first, "Промокод не сработал в первом заказе"
        logger.info("✅ Первый заказ: промокод применён")

        # Оформить первый заказ
        cart_page.proceed_to_checkout()
        time.sleep(3)

        if "my-account" in browser.current_url or "login" in browser.current_url:
            account_page.login(username, "TestPass123!")
            time.sleep(3)
            browser.get("https://pizzeria.skillbox.cc/cart/")
            time.sleep(2)
            cart_page.proceed_to_checkout()
            time.sleep(3)

        checkout_page = CheckoutPage(browser)
        checkout_page.fill_billing_details(
            username, "Тест", "ул. Тестовая, 1", "Москва", "Москва", "123456", "89991234567", f"{username}@test.com"
        )
        checkout_page.select_cash_on_delivery()
        time.sleep(2)
        checkout_page.confirm_order()
        time.sleep(3)
        logger.info("Первый заказ оформлен")

        # Второй заказ — попробовать тот же промокод
        main_page.open()
        time.sleep(2)
        main_page.add_pizza_to_cart_by_index(1)
        main_page.go_to_cart()
        time.sleep(2)

        total_before_second = cart_page.get_total_price()
        logger.info(f"Сумма до промокода (заказ 2): {total_before_second}")

        cart_page.apply_promo_code("GIVEMEHALYAVA")
        time.sleep(3)

        total_after_second = cart_page.get_total_price()
        logger.info(f"Сумма после попытки (заказ 2): {total_after_second}")

        assert total_before_second == total_after_second, \
            "Промокод сработал повторно — ошибка!"
        logger.info("✅ Второй заказ: промокод не применился повторно")
