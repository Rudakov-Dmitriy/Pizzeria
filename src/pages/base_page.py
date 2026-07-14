from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from src.utils.logger import setup_logger

logger = setup_logger("BasePage")


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        logger.info(f"Открытие URL: {url}")
        self.driver.get(url)

    def find(self, by, value):
        return self.driver.find_element(by, value)

    def find_all(self, by, value):
        return self.driver.find_elements(by, value)

    def click(self, by, value):
        logger.info(f"Клик: {by}={value}")
        element = self.wait.until(EC.element_to_be_clickable((by, value)))
        element.click()

    def type(self, by, value, text):
        logger.info(f"Ввод '{text}' в {by}={value}")
        element = self.wait.until(EC.presence_of_element_located((by, value)))
        element.clear()
        element.send_keys(text)

    def get_text(self, by, value):
        element = self.wait.until(EC.presence_of_element_located((by, value)))
        return element.text

    def hover(self, by, value):
        logger.info(f"Наведение на {by}={value}")
        element = self.find(by, value)
        ActionChains(self.driver).move_to_element(element).perform()

    def is_displayed(self, by, value):
        try:
            return self.find(by, value).is_displayed()
        except Exception:
            return False
