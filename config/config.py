class Config:
    BASE_URL = "https://the-internet.herokuapp.com/login"
    VALID_USERNAME = "tomsmith"
    VALID_PASSWORD = "SuperSecretPassword!"
    BROWSER = "chrome"  # chrome, firefox, edge
    HEADLESS = False
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20
    PAGE_LOAD_TIMEOUT = 30
    
    # Logging configuration
    LOG_LEVEL = "INFO"
    LOG_FILE = "logs/automation.log"
    CONSOLE_LOG = True
    
    # Screenshot configuration
    SCREENSHOT_ON_FAILURE = True
    SCREENSHOT_DIR = "screenshots"