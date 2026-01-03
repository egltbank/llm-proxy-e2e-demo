import allure
from e2e_backend.schemas.account_api_keys_schemas import AccountApiKeyData
from e2e_backend.verify.verify_helpers import VerifyHelpers


class AccountApiKeyVerify:
    @allure.step("Verify account API key data")
    def account_api_key_data(
        self, actual_key: AccountApiKeyData, expected_key: AccountApiKeyData
    ):
        VerifyHelpers.verify_field_equality(actual_key.name, expected_key.name, "Name")
        VerifyHelpers.verify_field_equality(
            actual_key.description, expected_key.description, "Description"
        )

    @allure.step("Verify account API key in list")
    def account_api_key_in_list(
        self, expected_key: AccountApiKeyData, keys: list[AccountApiKeyData]
    ):
        VerifyHelpers.verify_item_in_list(expected_key, keys, "id")

    @allure.step("Verify account API key not in list")
    def account_api_key_not_in_list(
        self, key: AccountApiKeyData, keys: list[AccountApiKeyData]
    ):
        VerifyHelpers.verify_item_not_in_list(key, keys, "id")

    @allure.step("Verify account API keys list is not empty")
    def account_api_keys_list_not_empty(self, keys_list: list[AccountApiKeyData]):
        VerifyHelpers.verify_list_not_empty(keys_list, "Account API keys list")

    @allure.step("Verify account API key is blocked")
    def account_api_key_is_blocked(self, key: AccountApiKeyData, block_data: dict):
        VerifyHelpers.verify_item_is_blocked(key, block_data)

    @allure.step("Verify account API key is not blocked")
    def account_api_key_is_not_blocked(self, key: AccountApiKeyData):
        VerifyHelpers.verify_item_is_not_blocked(key)
