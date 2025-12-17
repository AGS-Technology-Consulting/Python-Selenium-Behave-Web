from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from config.config import Config
from utils.logger import Logger

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)
        self.logger = Logger.get_logger(self.__class__.__name__)
    
    def navigate_to(self, url):
        self.logger.info(f"Navigating to URL: {url}")
        self.driver.get(url)
        self.logger.debug(f"Successfully navigated to: {url}")
    
    def find_element(self, locator):
        self.logger.debug(f"Finding element: {locator}")
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator):
        self.logger.debug(f"Finding elements: {locator}")
        return self.wait.until(EC.presence_of_all_elements_located(locator))
    
    def click(self, locator):
        self.logger.info(f"Clicking element: {locator}")
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        self.logger.debug(f"Clicked element: {locator}")
    
    def send_keys(self, locator, text):
        self.logger.info(f"Entering text into element: {locator}")
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
        self.logger.debug(f"Text entered into element: {locator}")
    
    def get_text(self, locator):
        element = self.find_element(locator)
        text = element.text
        self.logger.debug(f"Got text '{text}' from element: {locator}")
        return text
    
    def is_element_visible(self, locator, timeout=None):
        try:
            if timeout:
                wait = WebDriverWait(self.driver, timeout)
                wait.until(EC.visibility_of_element_located(locator))
            else:
                self.wait.until(EC.visibility_of_element_located(locator))
            self.logger.debug(f"Element is visible: {locator}")
            return True
        except TimeoutException:
            self.logger.debug(f"Element is not visible: {locator}")
            return False
    
    def get_page_title(self):
        title = self.driver.title
        self.logger.debug(f"Page title: {title}")
        return title
