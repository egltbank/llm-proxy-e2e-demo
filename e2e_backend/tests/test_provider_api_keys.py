import allure
from datetime import datetime, timedelta, timezone


from e2e_backend.schemas.provider_api_keys_schemas import ProviderApiKeyData
from e2e_backend.schemas.providers_schemas import ProviderData


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Admin API")
@allure.suite("API ключи провайдеров")
class TestProviderApiKeys:
    @allure.title("Создание и получение API ключа из списка")
    def test_get_provider_api_keys_list(
        self,
        provider_api_key_steps,
        provider_api_key_verify,
        crud_provider_api_key,
        provider_test,
    ):
        # Get API keys for the provider
        keys = provider_api_key_steps.get_provider_api_keys_list(provider_test)

        # Verify the list is not empty
        provider_api_key_verify.provider_api_keys_list_not_empty(keys)

        # Verify the created key is in the list
        provider_api_key_verify.provider_api_key_in_list(crud_provider_api_key, keys)

    @allure.title("Обновление API ключа провайдера")
    def test_provider_api_key_update(
        self,
        provider_api_key_steps,
        provider_api_key_verify,
        crud_provider_api_key,
        provider_test,
        crud_pool,
    ):
        # Update the API key
        update_data = {
            "id": crud_provider_api_key.id,
            "pool_id": crud_pool.id,
            "url": "https://updated-test-provider-api.example.com",
        }
        provider_api_key_steps.update_provider_api_key(provider_test, update_data)

        # Get the updated API key
        updated_key = provider_api_key_steps.get_provider_api_key(crud_provider_api_key)

        # Verify the update
        provider_api_key_verify.provider_api_key_data(
            actual_key=updated_key,
            expected_key=crud_provider_api_key.model_copy(update=update_data),
        )

    @allure.title("Блокировка и разблокировка API ключа провайдера")
    def test_provider_api_key_block_and_unblock(
        self,
        provider_api_key_steps,
        provider_api_key_verify,
        crud_provider_api_key,
        provider_test,
    ):
        # Block the API key
        future_time = datetime.now(timezone.utc) + timedelta(minutes=1000)
        block_data = {
            "block_reason": "test block",
            "blocked_until": future_time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        provider_api_key_steps.block_provider_api_key(crud_provider_api_key, block_data)

        # Get the blocked API key
        blocked_key = provider_api_key_steps.get_provider_api_key(crud_provider_api_key)

        # Verify the API key is blocked
        provider_api_key_verify.provider_api_key_is_blocked(blocked_key, block_data)

        # Unblock the API key
        provider_api_key_steps.unblock_provider_api_key(crud_provider_api_key)

        # Get the unblocked API key
        unblocked_key = provider_api_key_steps.get_provider_api_key(
            crud_provider_api_key
        )

        # Verify the API key is not blocked
        provider_api_key_verify.provider_api_key_is_not_blocked(unblocked_key)

    @allure.title("Удаление API ключа провайдера")
    def test_provider_api_key_deletion(
        self,
        provider_api_key_steps,
        provider_api_key_verify,
        crud_provider_api_key,
        provider_test,
        crud_pool,
    ):
        # Create a new API key for deletion
        key_request_data = {
            "api_key": "test_api_key_for_deletion",
            "pool_id": crud_pool.id,
            "url": "https://test-provider-api-deletion.example.com",
        }
        key_id = provider_api_key_steps.create_provider_api_key(
            provider_test, key_request_data
        )
        key_to_delete = ProviderApiKeyData(
            id=key_id,
            provider_id=provider_test.id,
            api_key="test_api_key_for_deletion",
            pool_id=crud_pool.id,
            url="https://test-provider-api-deletion.example.com",
        )

        # Delete the API key
        provider_api_key_steps.delete_provider_api_key(key_to_delete)

        # Get API keys for the provider
        keys = provider_api_key_steps.get_provider_api_keys_list(provider_test)

        # Verify the deleted API key is not in the list
        provider_api_key_verify.provider_api_key_not_in_list(key_to_delete, keys)

    @allure.title("Создание API ключа для несуществующего провайдера")
    def test_create_provider_api_key_with_invalid_provider(
        self, provider_api_key_steps, provider_api_key_verify, crud_pool
    ):
        # Create an invalid provider
        invalid_provider = ProviderData(
            id=999999, name="invalid", check_pd=False, is_disabled=False
        )

        # Try to create an API key with an invalid provider
        key_request_data = {
            "api_key": "test_api_key_for_invalid_provider",
            "pool_id": crud_pool.id,
            "url": "https://test-invalid-provider.example.com",
        }

        provider_api_key_steps.create_provider_api_key(
            invalid_provider, key_request_data, expected_status_code=400
        )
