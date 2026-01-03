import allure

from e2e_backend.schemas.providers_schemas import ProviderData


class ProviderSteps:
    def __init__(self, providers_api_client):
        self.client = providers_api_client

    @allure.step("Update provider")
    def update_provider(self, data: dict, expected_status_code: int = 200) -> None:
        response = self.client.update_provider(data)
        self.client.assert_status_code(response, expected_status_code)
        return response

    @allure.step("Get providers list")
    def get_providers_list(self) -> list[ProviderData]:
        response = self.client.get_providers_list()
        self.client.assert_status_code(response, 200)
        return [ProviderData(**p) for p in self.client.parse_response(response)]

    @allure.step("Get provider by ID")
    def get_provider(
        self, provider: ProviderData, expected_status_code: int = 200
    ) -> ProviderData:
        response = self.client.get_provider(provider.id)
        self.client.assert_status_code(response, expected_status_code)
        if expected_status_code == 200:
            return ProviderData(**self.client.parse_response(response))
        return response
