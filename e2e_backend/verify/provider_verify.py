import allure
from e2e_backend.schemas.providers_schemas import ProviderData
from e2e_backend.verify.verify_helpers import VerifyHelpers


class ProviderVerify:
    @allure.step("Verify provider data")
    def provider_data(
        self, actual_provider: ProviderData, expected_provider: ProviderData
    ):
        VerifyHelpers.verify_field_equality(
            actual_provider.name, expected_provider.name, "Name"
        )
        VerifyHelpers.verify_field_equality(
            actual_provider.check_pd, expected_provider.check_pd, "check_pd"
        )
        VerifyHelpers.verify_field_equality(
            actual_provider.is_disabled, expected_provider.is_disabled, "is_disabled"
        )

    @allure.step("Verify provider in list")
    def provider_in_list(
        self, expected_provider: ProviderData, providers: list[ProviderData]
    ):
        VerifyHelpers.verify_item_in_list(expected_provider, providers, "id")

    @allure.step("Verify providers list is not empty")
    def providers_list_not_empty(self, providers_list: list[ProviderData]):
        VerifyHelpers.verify_list_not_empty(providers_list, "Providers list")

    @allure.step("Verify provider ID")
    def provider_id(self, provider: ProviderData, expected_id: int):
        VerifyHelpers.verify_field_equality(provider.id, expected_id, "Provider ID")
