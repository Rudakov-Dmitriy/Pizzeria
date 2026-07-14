import time
import allure
import pytest
from src.pages.bonus_page import BonusPage
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


@allure.suite("Флоу с бонусной системой")
@pytest.mark.usefixtures("browser")
class TestBonusFlow:

    @allure.title("Регистрация в бонусной программе — успешная активация")
    def test_bonus_registration_success(self, browser):
        bonus_page = BonusPage(browser)
        bonus_page.open()
        time.sleep(2)

        bonus_page.fill_form("Андрей", "89991234567")
        bonus_page.submit()
        time.sleep(3)

        assert bonus_page.is_success(), "Бонусная программа не активирована"
        logger.info("✅ Бонусная программа активирована успешно")

    @allure.title("Валидация: пустое имя")
    def test_bonus_empty_name(self, browser):
        bonus_page = BonusPage(browser)
        bonus_page.open()
        time.sleep(2)

        bonus_page.fill_form("", "89991234567")
        bonus_page.submit()
        time.sleep(2)

        # Должна быть ошибка валидации
        assert not bonus_page.is_success(), "Форма принята с пустым именем"
        logger.info("✅ Пустое имя: валидация работает")

    @allure.title("Валидация: пустой телефон")
    def test_bonus_empty_phone(self, browser):
        bonus_page = BonusPage(browser)
        bonus_page.open()
        time.sleep(2)

        bonus_page.fill_form("Андрей", "")
        bonus_page.submit()
        time.sleep(2)

        assert not bonus_page.is_success(), "Форма принята с пустым телефоном"
        logger.info("✅ Пустой телефон: валидация работает")

    @allure.title("Валидация: некорректный телефон")
    def test_bonus_invalid_phone(self, browser):
        bonus_page = BonusPage(browser)
        bonus_page.open()
        time.sleep(2)

        bonus_page.fill_form("Андрей", "123")
        bonus_page.submit()
        time.sleep(2)

        assert not bonus_page.is_success(), "Форма принята с некорректным телефоном"
        logger.info("✅ Некорректный телефон: валидация работает")
