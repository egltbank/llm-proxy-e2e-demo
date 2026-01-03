import allure
from datetime import datetime, timedelta, timezone

from e2e_backend.schemas.accounts_schemas import AccountData


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Admin API")
@allure.suite("API ключи аккаунтов")
class TestAccountApiKeys:
    @allure.title("Создание и получение API ключа из списка")
    def test_get_account_api_keys_list(
        self,
        account_api_key_steps,
        account_api_key_verify,
        crud_account_api_key,
        crud_account,
    ):
        # Get API keys for the account
        keys = account_api_key_steps.get_account_api_keys_list(crud_account)

        # Verify the list is not empty
        account_api_key_verify.account_api_keys_list_not_empty(keys)

        # Verify the created key is in the list
        account_api_key_verify.account_api_key_in_list(crud_account_api_key, keys)

    @allure.title("Блокировка и разблокировка API ключа аккаунта")
    def test_account_api_key_block_and_unblock(
        self,
        account_api_key_steps,
        account_api_key_verify,
        crud_account_api_key,
        crud_account,
    ):
        # Block the API key
        future_time = datetime.now(timezone.utc) + timedelta(minutes=1000)
        block_data = {
            "block_reason": "test block",
            "blocked_until": future_time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        account_api_key_steps.block_account_api_key(crud_account_api_key, block_data)

        # Get the blocked API key
        blocked_key = account_api_key_steps.get_account_api_key(
            crud_account, crud_account_api_key.id
        )

        # Verify the API key is blocked
        account_api_key_verify.account_api_key_is_blocked(blocked_key, block_data)

        # Unblock the API key
        account_api_key_steps.unblock_account_api_key(crud_account_api_key)

        # Get the unblocked API key
        unblocked_key = account_api_key_steps.get_account_api_key(
            crud_account, crud_account_api_key.id
        )

        # Verify the API key is not blocked
        account_api_key_verify.account_api_key_is_not_blocked(unblocked_key)

    @allure.title("Удаление API ключа аккаунта")
    def test_account_api_key_deletion(
        self,
        account_api_key_steps,
        account_api_key_verify,
        crud_account_api_key,
        crud_account,
        crud_pool,
    ):
        # Create a new API key for deletion
        key_request_data = {
            "description": "autotest api key",
            "name": "test_api_key_for_deletion",
            "email": crud_account.communication_email,
        }
        wrapped_key = account_api_key_steps.create_account_api_key(
            crud_account, key_request_data
        )
        # Get the created API key using the ID
        key_to_delete = account_api_key_steps.get_account_api_key(
            crud_account, wrapped_key.id
        )

        # Delete the API key
        account_api_key_steps.delete_account_api_key(key_to_delete)

        # Get API keys for the account
        keys = account_api_key_steps.get_account_api_keys_list(crud_account)

        # Verify the deleted API key is not in the list
        account_api_key_verify.account_api_key_not_in_list(key_to_delete, keys)

    @allure.title("Создание API ключа для несуществующего аккаунта")
    def test_create_account_api_key_with_invalid_account(
        self, account_api_key_steps, account_api_key_verify, crud_pool
    ):
        # Create an invalid account
        invalid_account = AccountData(
            id=999999, name="invalid", tenant="invalid", pool_id=crud_pool.id
        )

        # Try to create an API key with an invalid account
        key_request_data = {
            "description": "autotest api key",
            "name": "test_api_key_for_invalid_account",
        }

        account_api_key_steps.create_account_api_key(
            invalid_account, key_request_data, expected_status_code=400
        )
