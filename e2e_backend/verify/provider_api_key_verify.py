import allure
from e2e_backend.schemas.provider_api_keys_schemas import ProviderApiKeyData
from e2e_backend.verify.verify_helpers import VerifyHelpers


class ProviderApiKeyVerify:
    @allure.step("Verify provider API key data")
    def provider_api_key_data(
        self, actual_key: ProviderApiKeyData, expected_key: ProviderApiKeyData
    ):
        VerifyHelpers.verify_field_equality(
            actual_key.provider_id, expected_key.provider_id, "Provider ID"
        )
        VerifyHelpers.verify_field_equality(
            actual_key.pool_id, expected_key.pool_id, "Pool ID"
        )
        VerifyHelpers.verify_field_equality(actual_key.url, expected_key.url, "URL")

    @allure.step("Verify provider API key in list")
    def provider_api_key_in_list(
        self, expected_key: ProviderApiKeyData, keys: list[ProviderApiKeyData]
    ):
        VerifyHelpers.verify_item_in_list(expected_key, keys, "id")

    @allure.step("Verify provider API key not in list")
    def provider_api_key_not_in_list(
        self, key: ProviderApiKeyData, keys: list[ProviderApiKeyData]
    ):
        VerifyHelpers.verify_item_not_in_list(key, keys, "id")

    @allure.step("Verify provider API keys list is not empty")
    def provider_api_keys_list_not_empty(self, keys_list: list[ProviderApiKeyData]):
        VerifyHelpers.verify_list_not_empty(keys_list, "Provider API keys list")

    @allure.step("Verify provider API key is blocked")
    def provider_api_key_is_blocked(self, key: ProviderApiKeyData, block_data: dict):
        VerifyHelpers.verify_item_is_blocked(key, block_data)

    @allure.step("Verify provider API key is not blocked")
    def provider_api_key_is_not_blocked(self, key: ProviderApiKeyData):
        VerifyHelpers.verify_item_is_not_blocked(key)
