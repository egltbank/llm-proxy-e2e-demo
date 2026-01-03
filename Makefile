.PHONY: help install test test-prod lint run clean allure-results allure-report

help:
	@echo "Available commands:"
	@echo "  make install   - Install project dependencies"
	@echo "  make test      - Run tests using pytest with development environment"
	@echo "  make test-prod - Run tests using pytest with production environment"
	@echo "  make lint      - Run code linting (flake8 and black)"
	@echo "  make clean     - Remove temporary and compiled files"

install:
	@echo "Installing dependencies..."
	@poetry install

test:
	@echo "Running tests with development environment..."
	@pytest --disable-warnings -q

lint:
	@echo "Running flake8..."
	@poetry run flake8 .
	@echo "Checking code style with black..."
	@poetry run black --check .

lint_fix:
	@echo "Checking code style with black..."
	@poetry run black .

# Run tests and generate allure results
allure-results:
	@echo "Running tests with Allure reporting enabled..."
	@pytest --alluredir=allure-results

# Generate the Allure report
allure-report:
	@echo "Generating Allure report..."
	@allure generate allure-results -o allure-report --clean

# Open the Allure report in your default browser
allure-open: allure-report
	@echo "Opening Allure report..."
	@allure open allure-report


clean:
	@echo "Cleaning up temporary files..."
	@find . -type f -name "*.pyc" -delete
	@find . -type d -name "__pycache__" -delete
