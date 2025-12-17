from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "a[href='/logout']")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def enter_username(self, username):
        self.logger.info(f"Entering username: {username}")
        self.send_keys(self.USERNAME_INPUT, username)
    
    def enter_password(self, password):
        self.logger.info("Entering password: ********")
        self.send_keys(self.PASSWORD_INPUT, password)
    
    def click_login_button(self):
        self.logger.info("Clicking login button")
        self.click(self.LOGIN_BUTTON)
    
    def login(self, username, password):
        self.logger.info(f"Attempting login with username: {username}")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
    
    def get_flash_message(self):
        message = self.get_text(self.FLASH_MESSAGE)
        self.logger.info(f"Flash message: {message.strip()}")
        return message
    
    def is_login_successful(self):
        is_successful = self.is_element_visible(self.LOGOUT_BUTTON, timeout=5)
        self.logger.info(f"Login successful: {is_successful}")
        return is_successful
    
    def is_on_login_page(self):
        on_login_page = self.is_element_visible(self.LOGIN_BUTTON, timeout=5)
        self.logger.debug(f"On login page: {on_login_page}")
        return on_login_page