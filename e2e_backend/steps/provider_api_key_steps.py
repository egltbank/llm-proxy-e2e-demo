import allure

from e2e_backend.schemas.provider_api_keys_schemas import ProviderApiKeyData
from e2e_backend.schemas.providers_schemas import ProviderData


class ProviderApiKeySteps:
    def __init__(self, provider_api_keys_api_client):
        self.client = provider_api_keys_api_client

    @allure.step("Create provider API key")
    def create_provider_api_key(
        self, provider: ProviderData, data: dict, expected_status_code: int = 200
    ) -> int:
        response = self.client.create_provider_api_key(provider.id, data)
        self.client.assert_status_code(response, expected_status_code)
        return self.client.parse_response(response).get("id")

    @allure.step("Update provider API key")
    def update_provider_api_key(
        self, provider: ProviderData, data: dict, expected_status_code: int = 200
    ) -> None:
        response = self.client.update_provider_api_key(provider.id, data)
        self.client.assert_status_code(response, expected_status_code)

    @allure.step("Get provider API keys list")
    def get_provider_api_keys_list(
        self, provider: ProviderData
    ) -> list[ProviderApiKeyData]:
        response = self.client.get_provider_api_keys_list(provider.id)
        self.client.assert_status_code(response, 200)
        return [ProviderApiKeyData(**k) for k in self.client.parse_response(response)]

    @allure.step("Get provider API key by ID")
    def get_provider_api_key(
        self, provider_api_key: ProviderApiKeyData, expected_status_code: int = 200
    ) -> ProviderApiKeyData:
        response = self.client.get_provider_api_keys_list(provider_api_key.provider_id)
        self.client.assert_status_code(response, expected_status_code)
        api_keys_list = [
            ProviderApiKeyData(**k) for k in self.client.parse_response(response)
        ]
        return next((p for p in api_keys_list if p.id == provider_api_key.id), None)

    @allure.step("Delete provider API key")
    def delete_provider_api_key(
        self,
        provider_api_key: ProviderApiKeyData,
        expected_status_code: int = 200,
    ) -> None:
        response = self.client.delete_provider_api_key(
            provider_api_key.provider_id, provider_api_key.id
        )
        self.client.assert_status_code(response, expected_status_code)

    @allure.step("Block provider API key")
    def block_provider_api_key(
        self, provider_api_key: ProviderApiKeyData, block_info: dict
    ) -> None:
        response = self.client.block_provider_api_key(
            provider_api_key.provider_id, provider_api_key.id, block_info
        )
        self.client.assert_status_code(response, 200)

    @allure.step("Unblock provider API key")
    def unblock_provider_api_key(self, provider_api_key: ProviderApiKeyData) -> None:
        response = self.client.unblock_provider_api_key(
            provider_api_key.provider_id, provider_api_key.id
        )
        self.client.assert_status_code(response, 200)
