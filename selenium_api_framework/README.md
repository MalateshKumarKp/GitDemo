# Selenium + API + Pytest Hybrid Automation Framework

This repository is a ready-to-run template for combining REST API tests and Selenium UI tests,
with a mock-driver fallback for environments without browsers or Selenium installed.

Features:
- Pytest-based tests
- Page Object Model (POM)
- API client (requests) with mock fallback
- Driver factory with Selenium + MockDriver fallback
- GitHub Actions CI workflow
- Dockerfile for containerized test runs
- tox.ini for local tox testing
- pytest-html report generation and Allure hooks (optional)
- Data-driven parameterized tests (JSON)

## Run tests locally
1. Create virtualenv and install requirements:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Run pytest with html report:
   ```bash
   pytest -q --html=reports/report.html
   ```

## Notes
- The project includes a MockDriver so CI environments without GUI can still run tests.
- To run real UI tests, install `selenium` and `webdriver-manager`, and ensure a browser (Chrome) is available.
