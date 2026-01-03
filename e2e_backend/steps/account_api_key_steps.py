import allure

from e2e_backend.schemas.account_api_keys_schemas import (
    AccountApiKeyData,
    AccountApiKeyCreateResponse,
)
from e2e_backend.schemas.accounts_schemas import AccountData


class AccountApiKeySteps:
    def __init__(self, account_api_keys_api_client):
        self.client = account_api_keys_api_client

    @allure.step("Create account API key")
    def create_account_api_key(
        self, account: AccountData, data: dict, expected_status_code: int = 200
    ) -> AccountApiKeyCreateResponse | None:
        response = self.client.create_account_api_key(account.id, data)
        self.client.assert_status_code(response, expected_status_code)
        if expected_status_code == 200:
            return AccountApiKeyCreateResponse(**self.client.parse_response(response))
        else:
            return None

    @allure.step("Update account API key")
    def update_account_api_key(
        self, account: AccountData, data: dict, expected_status_code: int = 200
    ) -> None:
        response = self.client.update_account_api_key(account.id, data)
        self.client.assert_status_code(response, expected_status_code)

    @allure.step("Get account API keys list")
    def get_account_api_keys_list(
        self, account: AccountData
    ) -> list[AccountApiKeyData]:
        response = self.client.get_account_api_keys_list(account.id)
        self.client.assert_status_code(response, 200)
        return [AccountApiKeyData(**k) for k in self.client.parse_response(response)]

    @allure.step("Get account API key by ID")
    def get_account_api_key(
        self, account: AccountData, api_key_id: int, expected_status_code: int = 200
    ) -> AccountApiKeyData:
        response = self.client.get_account_api_key(account.id, api_key_id)
        self.client.assert_status_code(response, expected_status_code)
        return AccountApiKeyData(**self.client.parse_response(response))

    @allure.step("Delete account API key")
    def delete_account_api_key(
        self,
        account_api_key: AccountApiKeyData,
        expected_status_code: int = 200,
    ) -> None:
        response = self.client.delete_account_api_key(
            account_api_key.account_id, account_api_key.id
        )
        self.client.assert_status_code(response, expected_status_code)

    @allure.step("Block account API key")
    def block_account_api_key(
        self, account_api_key: AccountApiKeyData, block_info: dict
    ) -> None:
        response = self.client.block_account_api_key(
            account_api_key.account_id, account_api_key.id, block_info
        )
        self.client.assert_status_code(response, 200)

    @allure.step("Unblock account API key")
    def unblock_account_api_key(self, account_api_key: AccountApiKeyData) -> None:
        response = self.client.unblock_account_api_key(
            account_api_key.account_id, account_api_key.id
        )
        self.client.assert_status_code(response, 200)
