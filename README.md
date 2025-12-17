# Selenium BDD Automation Framework with Behave & Allure

A robust Python-based BDD automation testing framework using Selenium, Behave (BDD), and Allure reporting with Page Object Model (POM) design pattern.

## 🚀 Features

- **BDD with Behave** - Behavior Driven Development using Gherkin syntax
- **Page Object Model (POM)** - Maintainable and reusable code structure
- **Selenium WebDriver** - Cross-browser automation testing
- **Comprehensive Logging** - Detailed logs in both console and file
- **Allure Reports** - Beautiful, interactive test execution reports
- **Screenshots on Failure** - Automatic screenshot capture for failed scenarios
- **CI/CD Ready** - GitHub Actions and Jenkins support
- **WebDriver Manager** - Automatic driver management
- **Multi-browser Support** - Chrome, Firefox, Edge

## 📁 Project Structure

```
selenium-behave-automation/
├── .github/
│   └── workflows/
│       └── behave-tests.yml        # GitHub Actions workflow
├── features/
│   ├── steps/
│   │   ├── __init__.py
│   │   └── login_steps.py          # Step definitions
│   ├── environment.py              # Behave hooks
│   └── login.feature               # Feature files (Gherkin)
├── pages/
│   ├── __init__.py
│   ├── base_page.py                # Base page with common methods
│   └── login_page.py               # Login page object
├── config/
│   ├── __init__.py
│   └── config.py                   # Configuration settings
├── utils/
│   ├── __init__.py
│   └── logger.py                   # Logging utility
├── logs/
│   └── automation.log              # Test execution logs
├── screenshots/                    # Failure screenshots
├── reports/                        # JUnit XML reports
├── allure-results/                 # Allure test results
├── allure-report/                  # Generated Allure report
├── Jenkinsfile                     # Jenkins pipeline configuration
├── README.md                       # This file
├── requirements.txt                # Python dependencies
└── behave.ini                      # Behave configuration
```

## 🛠️ Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git
- Java 8+ (for Allure report generation)
- Allure Command Line Tool

### Install Allure Command Line

**macOS:**
```bash
brew install allure
```

**Windows (using Scoop):**
```bash
scoop install allure
```

**Linux:**
```bash
wget https://github.com/allure-framework/allure2/releases/download/2.24.0/allure-2.24.0.tgz
tar -zxvf allure-2.24.0.tgz -C /opt/
sudo ln -s /opt/allure-2.24.0/bin/allure /usr/bin/allure
```

## 📦 Installation

1. **Clone the repository:**
```bash
git clone 
cd selenium-behave-automation
```

2. **Create virtual environment:**
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## ▶️ Running Tests

### Run all scenarios:
```bash
behave features/
```

### Run with Allure reporting:
```bash
behave -f allure_behave.formatter:AllureFormatter -o allure-results features/
allure serve allure-results
```

### Run specific feature:
```bash
behave features/login.feature
```

### Run scenarios with specific tag:
```bash
# Run smoke tests only
behave --tags=smoke features/

# Run critical tests only
behave --tags=critical features/

# Run all except negative tests
behave --tags=-negative features/
```

### Run in different browsers:
Edit `config/config.py` and change:
```python
BROWSER = "chrome"  # or "firefox" or "edge"
```

### Run in headless mode:
Edit `config/config.py` and change:
```python
HEADLESS = True
```

### Run with verbose output:
```bash
behave --verbose features/
```

### Generate JUnit XML report:
```bash
behave --junit --junit-directory reports features/
```

### Complete command with Allure:
```bash
behave -f allure_behave.formatter:AllureFormatter -o allure-results --junit --junit-directory reports features/
allure serve allure-results
```

## 📊 Test Scenarios

The framework includes the following test scenarios:

| Scenario | Description | Tags | Expected Result |
|----------|-------------|------|-----------------|
| Successful login with valid credentials | Login with correct username and password | @smoke @critical | PASS ✅ |
| Login fails with invalid username | Login with incorrect username | @smoke @critical | PASS ✅ |
| Login fails with invalid password | Login with incorrect password | @smoke @critical | PASS ✅ |
| Login fails with empty credentials | Login with no credentials | @regression @negative | PASS ✅ |
| Login with multiple invalid credentials | Data-driven tests with various invalid inputs | @regression | PASS ✅ |


## 📸 Screenshots on Failure

The framework automatically captures screenshots when scenarios fail:

- Screenshots are saved in the `screenshots/` directory
- Automatically attached to Allure reports
- Filename format: `scenario_name_YYYYMMDD_HHMMSS.png`
- Full page screenshots for complete context

Configure in `config/config.py`:
```python
SCREENSHOT_ON_FAILURE = True
SCREENSHOT_DIR = "screenshots"
```

## 📝 Logging

Logs are generated in two formats:

1. **Console Output** - Real-time logs during test execution
2. **File Logging** - Detailed logs saved to `logs/automation.log`

### Configure Logging:
Edit `config/config.py`:
```python
LOG_LEVEL = "INFO"      # DEBUG, INFO, WARNING, ERROR, CRITICAL
CONSOLE_LOG = True
LOG_FILE = "logs/automation.log"
```

## 📈 Allure Reports

Allure provides rich, interactive reports with:

- **Overview** - Test execution summary with statistics
- **Behaviors** - BDD-style feature/story organization
- **Suites** - Tests organized by features
- **Graphs** - Visual representation of test results
- **Timeline** - Execution timeline
- **Categories** - Failed tests categorization
- **Screenshots** - Automatic attachment of failure screenshots

### Generate Allure Report:
```bash
# Run tests with Allure
behave -f allure_behave.formatter:AllureFormatter -o allure-results features/

# Serve report (opens in browser)
allure serve allure-results

# Generate static report
allure generate allure-results --clean -o allure-report
allure open allure-report
```

## ⚙️ Configuration

Edit `config/config.py` to customize:

```python
class Config:
    BASE_URL = "https://the-internet.herokuapp.com/login"
    BROWSER = "chrome"          # chrome, firefox, edge
    HEADLESS = False            # True for CI/CD
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20
    PAGE_LOAD_TIMEOUT = 30
    LOG_LEVEL = "INFO"
    SCREENSHOT_ON_FAILURE = True
```

## 🔄 CI/CD Integration

### GitHub Actions

The framework includes a GitHub Actions workflow that:
- Runs on push and pull requests
- Executes BDD tests with Allure reporting
- Supports multiple browsers
- Generates and publishes Allure reports
- Archives screenshots and logs

**View Reports:**
1. Go to Actions tab
2. Click on workflow run
3. Download artifacts or view on GitHub Pages

### Jenkins

The framework includes a Jenkinsfile that:
- Runs tests in different browsers
- Generates Allure reports
- Publishes reports in Jenkins UI
- Archives screenshots and logs
- Sends notifications

**Setup:**
1. Install "Allure Jenkins Plugin"
2. Create Pipeline job
3. Point to your repository
4. Jenkins auto-detects Jenkinsfile

## 🏷️ Tags

Use tags to organize and run specific tests:

```gherkin
@smoke          # Smoke tests
@regression     # Regression tests
@critical       # Critical tests
@negative       # Negative test scenarios
```

Run specific tags:
```bash
behave --tags=smoke features/
behave --tags=smoke,critical features/
behave --tags=-negative features/
```

## 🌐 Multi-Browser Testing

Configure browser in `config/config.py`:

```python
BROWSER = "chrome"    # Default
BROWSER = "firefox"   # Firefox
BROWSER = "edge"      # Microsoft Edge
```

Or run from command line:
```bash
# You can create a script to override config
python run_tests.py --browser chrome
python run_tests.py --browser firefox
```

## 🐛 Troubleshooting

### Issue: WebDriver not found
```bash
# Install webdriver-manager
pip install webdriver-manager
```

### Issue: Allure command not found
```bash
# Install Allure CLI (see Prerequisites)
allure --version
```

### Issue: Import errors
```bash
pip install -r requirements.txt
```

### Issue: Browser not launching
- Check browser is installed
- Try different browser in config
- Check firewall/antivirus settings

### Issue: Screenshots not captured
- Check `SCREENSHOT_ON_FAILURE = True`
- Verify directory permissions
- Check logs for errors

### Issue: Tests running in background (headless)
```python
# Set in config.py
HEADLESS = False
```

## 📊 Sample Commands

```bash
# Run all tests with Allure
behave -f allure_behave.formatter:AllureFormatter -o allure-results features/
allure serve allure-results

# Run smoke tests only
behave --tags=smoke -f allure_behave.formatter:AllureFormatter -o allure-results features/

# Run with JUnit report
behave --junit --junit-directory reports features/

# Run specific scenario by name
behave --name "Successful login" features/

# Run with verbose output
behave --verbose features/

# Dry run (check syntax without execution)
behave --dry-run features/

# Show available steps
behave --steps-catalog features/
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request


---

**Happy BDD Testing! 🎉**