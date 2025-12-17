from behave import given, when, then
from pages.login_page import LoginPage
from config.config import Config
from utils.logger import Logger

# Try to import allure, but make it optional
try:
    import allure
    ALLURE_AVAILABLE = True
except ImportError:
    ALLURE_AVAILABLE = False
    class allure:
        @staticmethod
        def step(name):
            def decorator(func):
                return func
            return decorator

logger = Logger.get_logger("LoginSteps")

@given('I am on the login page')
def step_navigate_to_login_page(context):
    if ALLURE_AVAILABLE:
        with allure.step("Navigate to login page"):
            logger.info("Navigating to login page")
            context.login_page = LoginPage(context.driver)
            context.login_page.navigate_to(Config.BASE_URL)
    else:
        logger.info("Navigating to login page")
        context.login_page = LoginPage(context.driver)
        context.login_page.navigate_to(Config.BASE_URL)

@when('I enter username "{username}"')
def step_enter_username(context, username):
    if ALLURE_AVAILABLE:
        with allure.step(f"Enter username: {username}"):
            logger.info(f"Entering username: {username}")
            context.login_page.enter_username(username)
    else:
        logger.info(f"Entering username: {username}")
        context.login_page.enter_username(username)

@when('I enter password "{password}"')
def step_enter_password(context, password):
    if ALLURE_AVAILABLE:
        with allure.step("Enter password"):
            logger.info("Entering password")
            context.login_page.enter_password(password)
    else:
        logger.info("Entering password")
        context.login_page.enter_password(password)

@when('I click on login button')
def step_click_login(context):
    if ALLURE_AVAILABLE:
        with allure.step("Click on login button"):
            logger.info("Clicking login button")
            context.login_page.click_login_button()
    else:
        logger.info("Clicking login button")
        context.login_page.click_login_button()

@then('I should be logged in successfully')
def step_verify_login_success(context):
    if ALLURE_AVAILABLE:
        with allure.step("Verify login is successful"):
            logger.info("Verifying login success")
            assert context.login_page.is_login_successful(), "Login was not successful"
    else:
        logger.info("Verifying login success")
        assert context.login_page.is_login_successful(), "Login was not successful"

@then('I should remain on login page')
def step_verify_on_login_page(context):
    if ALLURE_AVAILABLE:
        with allure.step("Verify user remains on login page"):
            logger.info("Verifying user is still on login page")
            assert context.login_page.is_on_login_page(), "User is not on login page"
    else:
        logger.info("Verifying user is still on login page")
        assert context.login_page.is_on_login_page(), "User is not on login page"

@then('I should see success message "{message}"')
def step_verify_success_message(context, message):
    if ALLURE_AVAILABLE:
        with allure.step(f"Verify success message: {message}"):
            logger.info(f"Verifying success message: {message}")
            flash_message = context.login_page.get_flash_message()
            assert message in flash_message, f"Expected '{message}' in flash message, but got '{flash_message}'"
    else:
        logger.info(f"Verifying success message: {message}")
        flash_message = context.login_page.get_flash_message()
        assert message in flash_message, f"Expected '{message}' in flash message, but got '{flash_message}'"

@then('I should see error message "{message}"')
def step_verify_error_message(context, message):
    if ALLURE_AVAILABLE:
        with allure.step(f"Verify error message: {message}"):
            logger.info(f"Verifying error message: {message}")
            flash_message = context.login_page.get_flash_message()
            assert message in flash_message, f"Expected '{message}' in flash message, but got '{flash_message}'"
    else:
        logger.info(f"Verifying error message: {message}")
        flash_message = context.login_page.get_flash_message()
        assert message in flash_message, f"Expected '{message}' in flash message, but got '{flash_message}'"
