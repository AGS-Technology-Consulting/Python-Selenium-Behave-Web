import os
import platform
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from config.config import Config
from utils.logger import Logger

# Try to import allure, but make it optional
try:
    import allure
    ALLURE_AVAILABLE = True
except ImportError:
    ALLURE_AVAILABLE = False

def before_all(context):
    """Setup before all tests"""
    logger = Logger.get_logger("Environment")
    logger.info("=" * 80)
    logger.info("TEST EXECUTION STARTED")
    logger.info("=" * 80)
    
    # Create required directories
    for directory in [Config.SCREENSHOT_DIR, "logs", "reports", "allure-results"]:
        if not os.path.exists(directory):
            os.makedirs(directory)
            logger.info(f"Created directory: {directory}")

def before_scenario(context, scenario):
    """Setup before each scenario"""
    logger = Logger.get_logger("Environment")
    logger.info("=" * 80)
    logger.info(f"SCENARIO STARTED: {scenario.name}")
    logger.info("=" * 80)
    
    # Initialize browser
    browser = Config.BROWSER.lower()
    
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if Config.HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        
        # Fix for macOS ARM architecture
        system = platform.system()
        machine = platform.machine()
        logger.info(f"Detected system: {system}, architecture: {machine}")
        
        try:
            # Install and get the driver path
            driver_path = ChromeDriverManager().install()
            logger.info(f"ChromeDriver path: {driver_path}")
            
            # On macOS ARM, the actual chromedriver might be in a subdirectory
            if system == "Darwin" and "arm" in machine.lower():
                # Check if we need to navigate to the actual chromedriver executable
                if os.path.isdir(driver_path):
                    # Look for the actual chromedriver executable
                    for root, dirs, files in os.walk(driver_path):
                        if "chromedriver" in files:
                            driver_path = os.path.join(root, "chromedriver")
                            logger.info(f"Found chromedriver at: {driver_path}")
                            break
                
                # Make sure it's executable
                if os.path.exists(driver_path):
                    os.chmod(driver_path, 0o755)
                    logger.info("Set chromedriver as executable")
            
            service = ChromeService(executable_path=driver_path)
            context.driver = webdriver.Chrome(service=service, options=options)
            
        except Exception as e:
            logger.error(f"Error initializing ChromeDriver: {str(e)}")
            # Fallback: try using system chromedriver
            logger.info("Attempting to use system chromedriver")
            context.driver = webdriver.Chrome(options=options)
        
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if Config.HEADLESS:
            options.add_argument("--headless")
        
        try:
            driver_path = GeckoDriverManager().install()
            service = FirefoxService(executable_path=driver_path)
            context.driver = webdriver.Firefox(service=service, options=options)
        except Exception as e:
            logger.error(f"Error initializing GeckoDriver: {str(e)}")
            context.driver = webdriver.Firefox(options=options)
        
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        if Config.HEADLESS:
            options.add_argument("--headless")
        
        try:
            driver_path = EdgeChromiumDriverManager().install()
            service = EdgeService(executable_path=driver_path)
            context.driver = webdriver.Edge(service=service, options=options)
        except Exception as e:
            logger.error(f"Error initializing EdgeDriver: {str(e)}")
            context.driver = webdriver.Edge(options=options)
    
    # Set timeouts
    context.driver.implicitly_wait(Config.IMPLICIT_WAIT)
    context.driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
    context.driver.maximize_window()
    
    logger.info(f"Browser '{browser}' initialized successfully")

def after_scenario(context, scenario):
    """Cleanup after each scenario"""
    logger = Logger.get_logger("Environment")
    
    # Take screenshot on failure
    if scenario.status == "failed" and Config.SCREENSHOT_ON_FAILURE:
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            scenario_name = scenario.name.replace(" ", "_").replace("/", "_")
            screenshot_path = f"{Config.SCREENSHOT_DIR}/{scenario_name}_{timestamp}.png"
            
            context.driver.save_screenshot(screenshot_path)
            logger.info(f"Screenshot saved: {screenshot_path}")
            
            # Attach to Allure report if available
            if ALLURE_AVAILABLE:
                allure.attach(
                    context.driver.get_screenshot_as_png(),
                    name=f"Failure Screenshot - {scenario.name}",
                    attachment_type=allure.attachment_type.PNG
                )
        except Exception as e:
            logger.error(f"Failed to capture screenshot: {str(e)}")
    
    # Log scenario result
    logger.info("-" * 80)
    if scenario.status == "passed":
        logger.info(f"SCENARIO PASSED: {scenario.name}")
    elif scenario.status == "failed":
        logger.error(f"SCENARIO FAILED: {scenario.name}")
    logger.info("-" * 80)
    logger.info("")
    
    # Close browser
    if hasattr(context, 'driver'):
        context.driver.quit()
        logger.info("Browser closed")

def after_all(context):
    """Cleanup after all tests"""
    logger = Logger.get_logger("Environment")
    logger.info("=" * 80)
    logger.info("TEST EXECUTION COMPLETED")
    logger.info("=" * 80)