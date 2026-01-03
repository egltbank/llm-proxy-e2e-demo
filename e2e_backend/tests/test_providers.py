import allure


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Admin API")
@allure.suite("Провайдеры")
class TestProviders:
    @allure.title("Получение списка провайдеров")
    def test_get_providers_list(self, provider_steps, provider_verify, provider_test):
        providers_list = provider_steps.get_providers_list()
        provider_verify.providers_list_not_empty(providers_list)
        provider_verify.provider_in_list(provider_test, providers_list)

    @allure.title("Получение провайдера по ID")
    def test_get_provider_by_id(self, provider_steps, provider_verify, provider_test):
        provider = provider_steps.get_provider(provider_test)
        provider_verify.provider_data(provider, provider_test)

    @allure.title("Обновление провайдера")
    def test_provider_update(self, provider_steps, provider_verify, provider_test):
        update_data = {
            "id": provider_test.id,
            "is_disabled": (
                not provider_test.is_disabled
                if provider_test.is_disabled is not None
                else True
            ),
            "check_pd": (
                not provider_test.check_pd
                if provider_test.check_pd is not None
                else True
            ),
        }

        provider_steps.update_provider(update_data)

        # Get the updated provider
        updated_provider = provider_steps.get_provider(provider_test)

        # Verify the update
        provider_verify.provider_data(
            actual_provider=updated_provider,
            expected_provider=provider_test.model_copy(update=update_data),
        )

        # Revert the change
        revert_data = {"id": provider_test.id, "is_disabled": provider_test.is_disabled}

        provider_steps.update_provider(revert_data)

    @allure.title("Получение провайдера с несуществующим ID")
    def test_get_provider_with_invalid_id(
        self, provider_steps, provider_verify, provider_test
    ):
        provider_test.id = 999999
        provider_steps.get_provider(provider_test, expected_status_code=400)

    @allure.title("Обновление провайдера с несуществующим ID")
    def test_update_provider_with_invalid_id(self, provider_steps, provider_verify):
        invalid_id = 999999
        update_data = {"id": invalid_id, "is_disabled": True}

        provider_steps.update_provider(update_data, expected_status_code=400)
