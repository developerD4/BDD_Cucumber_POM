# Playwright BDD Automation Framework

A scalable, modular test automation framework using **Playwright + pytest-bdd + Allure**,
designed for teams where both developers and business stakeholders collaborate on test cases.

---

## Project Structure

```
automation_project/
├── conftest.py                          # Root: browser_context, page, allure hook
├── pytest.ini                           # pytest + allure + html + json config
├── requirements.txt                     # All dependencies
├── .env                                 # Credentials and URLs (never commit this)
│
├── config/
│   └── config.py                        # Loads .env values
│
├── pages/
│   ├── base_page.py                     # Shared methods — all pages inherit this
│   ├── login_page.py                    # LoginPage class
│   └── dashboard_page.py               # DashboardPage class
│
├── tests/
│   ├── test_login/
│   │   ├── conftest.py                  # login_page fixture
│   │   ├── features/
│   │   │   └── login.feature            # ← Business stakeholder writes this
│   │   └── step_defs/
│   │       └── test_login_steps.py      # ← Dev/QA writes this
│   │
│   └── test_dashboard/
│       ├── conftest.py                  # dashboard_page fixture
│       ├── features/
│       │   └── dashboard.feature        # ← Business stakeholder writes this
│       └── step_defs/
│           └── test_dashboard_steps.py  # ← Dev/QA writes this
│
└── utils/
    └── helpers.py                       # Reusable utility functions
```

---

## Who Writes What

| File | Owner | Language |
|---|---|---|
| `*.feature` | Business stakeholder / BA / PM | Plain English |
| `*_steps.py` | QA / Developer | Python |
| `pages/*.py` | QA / Developer | Python |

---

## Setup

### 1. Clone and install dependencies

```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Configure environment variables

Copy `.env` and fill in your values:

```bash
cp .env .env.local
```

Edit `.env`:
```
BASE_URL=https://your-app-url.com
LOGIN_USERNAME=valid@email.com
LOGIN_PASSWORD=validpassword
LOGIN_USERNAME_INVALID=invalid@email.com
LOGIN_PASSWORD_INVALID=wrongpassword
```

### 3. Install Allure CLI (required to view Allure reports)

**Windows (Scoop):**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression
scoop install allure
```

**macOS:**
```bash
brew install allure
```

**npm (any OS):**
```bash
npm install -g allure-commandline
```

---

## Running Tests

```bash
# Run ALL tests
pytest

# Run a specific module
pytest tests/test_login/

# Run a specific scenario by name
pytest -k "Successful login"

# Run headless (faster, no browser window)
pytest --headed=false
```

---

## Reports

After running tests, three types of reports are generated:

### HTML Report
```bash
# Auto-generated at:
open reports/html/report.html
```

### JSON Report
```bash
# Auto-generated at:
reports/json/report.json
```

### Allure Report (interactive)
```bash
# Serve live interactive report
allure serve allure-results

# OR generate static HTML
allure generate allure-results --clean -o allure-report
allure open allure-report
```

---

## Adding a New Module

To add a new module (e.g. Inventory), follow these 4 steps:

**1. Create the page object:**
```
pages/inventory_page.py
```

**2. Create the module folder:**
```
tests/test_inventory/
    conftest.py
    features/
        inventory.feature
    step_defs/
        test_inventory_steps.py
```

**3. Write the feature file** (business stakeholder):
```gherkin
Feature: Inventory Management
  Scenario: Add new item
    Given I am on the inventory page
    When I add a new item with valid details
    Then the item should appear in the list
```

**4. Write the step definitions** (dev/QA):
```python
from pytest_bdd import scenarios, given, when, then
scenarios("../features/inventory.feature")

@given("I am on the inventory page")
def open_inventory(inventory_page): pass

@when("I add a new item with valid details")
def add_item(inventory_page): ...

@then("the item should appear in the list")
def verify_item(inventory_page): ...
```

---

## Key Dependencies

| Package | Purpose |
|---|---|
| `pytest-playwright` | Playwright browser automation |
| `pytest-bdd` | BDD / Gherkin (.feature file) support |
| `allure-pytest` | Allure report integration |
| `pytest-html` | HTML report generation |
| `pytest-json-report` | JSON report generation |
| `python-dotenv` | Load .env credentials |
