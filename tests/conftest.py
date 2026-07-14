import os
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from src.utils.logger import setup_logger

load_dotenv()
logger = setup_logger("conftest")


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", default=False, help="Run in headless mode")


@pytest.fixture(scope="class")
def browser(pytestconfig):
    logger.info("=" * 50)
    logger.info("Запуск браузера")

    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.page_load_strategy = "eager"

    if pytestconfig.getoption("--headless") or os.getenv("SELENIUM_HEADLESS") == "true":
        options.add_argument("--headless=new")

    timeout = int(os.getenv("SELENIUM_TIMEOUT", 15))
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    driver.set_page_load_timeout(timeout)
    driver.implicitly_wait(timeout)
    driver.set_window_size(1920, 1080)

    logger.info("Браузер запущен успешно")
    yield driver

    logger.info("Закрытие браузера")
    driver.quit()
    logger.info("=" * 50)


@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", "https://pizzeria.skillbox.cc")
