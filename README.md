# LLM Proxy E2E Testing Guidelines

This document provides guidelines for developing and running end-to-end tests for the LLM Proxy platform.

## Build/Configuration Instructions

### Environment Setup

1. **Python Version**: This project requires Python 3.12 or higher.

2. **Poetry Installation**: This project uses Poetry for dependency management. If you don't have Poetry installed:
    ```shell
    pip install poetry
    ```

3. **Install Dependencies**:
   ```bash
   poetry install
   ```
   This will install all required dependencies using Poetry.

4. **Configuration**:
   - The base URL for the LLM Proxy service is configured in `config.py`
   - Default URL: `https://llm-proxy.llm-proxy.internal.ya-ruc1-dev1.dev.k8s.tcsbank.ru`
   - Modify this URL if you need to test against a different environment

### Custom PyPI Registry

The project is configured to use a custom PyPI registry at `https://registry.tcsbank.ru/repository/pypi-all/simple`. This is set in the `pyproject.toml` file.

## Testing Information

### Running Tests

1. **Run All Tests**:
   ```bash
   make test
   ```
   This runs all tests with the following pytest options:
   - `--maxfail=1`: Stops after the first failure
   - `--disable-warnings`: Suppresses warnings
   - `-q`: Quiet mode

2. **Run Specific Tests**:
   ```bash
   python -m pytest path/to/test_file.py::TestClass::test_method -v
   ```
   Example:
   ```bash
   python -m pytest e2e_backend/tests/test_pools.py::TestPools::test_pool_creation -v
   ```

3. **Run Tests with Allure Reporting**:
   ```bash
   make allure-results
   make allure-report
   make allure-open
   ```
   This generates and opens an Allure report with detailed test results.

### Test Structure

Tests are organized as follows:
- **Test Classes**: Group related tests (e.g., `TestModels`, `TestPools`)
- **Fixtures**: Defined in `conftest.py` for test setup and teardown
- **Steps**: Reusable test steps in the `e2e_backend/steps/` directory
- **Verification**: Assertion helpers in the `e2e_backend/verify/` directory
- **API Clients**: HTTP clients in the `e2e_backend/api_clients/` directory
- **Schemas**: Pydantic models in the `e2e_backend/schemas/` directory

### Adding New Tests

1. **Create a New Test File**:
   - Place it in the `e2e_backend/tests/` directory
   - Follow the naming convention: `test_*.py`

2. **Structure Your Test Class**:
   ```python
   import allure

   @allure.epic("LLM Platform")
   @allure.feature("LLM Proxy")
   @allure.story("Admin API")
   @allure.suite("Your Feature")
   class TestYourFeature:
       @allure.title("Test description")
       def test_something(self, required_fixtures):
           # Test implementation
           pass
   ```

3. **Add Required Fixtures**:
   - Use existing fixtures from `conftest.py` when possible
   - Create new fixtures in `conftest.py` if needed

4. **Example Test**:
   ```python
   import allure

   @allure.epic("LLM Platform")
   @allure.feature("LLM Proxy")
   @allure.story("Admin API")
   @allure.suite("Example")
   class TestExample:
       @allure.title("Example test")
       def test_example(self, models_api_client):
           # Get models list
           response = models_api_client.get_models_list()
           # Assert response status code
           assert response.status_code == 200
           # Assert response contains data
           assert len(response.json()) > 0
   ```

## Additional Development Information

### Code Style

The project uses:
- **flake8** for linting
- **black** for code formatting

Run linting checks:
```bash
make lint
```

Automatically format code:
```bash
make lint_fix
```

### Known Issues

1. **SSL Verification Warning**:
   - The API client makes unverified HTTPS requests to the LLM Proxy service
   - This generates warnings during test execution
   - This is expected behavior in the development environment

### Project Structure

- **API Clients**: Base and resource-specific API clients
  - `base_api_client.py`: Common HTTP client functionality
  - `models_api_client.py`: Client for Models API
  - `pools_api_client.py`: Client for Pools API

- **Steps**: Higher-level test actions
  - `model_steps.py`: Steps for model operations
  - `pool_steps.py`: Steps for pool operations

- **Verification**: Assertion helpers
  - `model_verify.py`: Verification for model operations
  - `pool_verify.py`: Verification for pool operations

- **Schemas**: Pydantic models for request/response validation
  - `models_schemas.py`: Schemas for model operations
  - `pools_schemas.py`: Schemas for pool operations
