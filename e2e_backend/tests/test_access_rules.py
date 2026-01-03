import allure

from e2e_backend.schemas.access_rules_schemas import AccessRuleData, AccessRuleType


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Admin API")
@allure.suite("Правила доступа")
class TestAccessRules:
    @allure.title("Создание и получение правила доступа из списка по аккаунту")
    def test_get_access_rules_by_account(
        self, access_rule_steps, access_rule_verify, crud_access_rule, crud_account
    ):
        # Get access rules for the account
        rules = access_rule_steps.get_access_rules_by_account(crud_account)

        # Verify the list is not empty
        access_rule_verify.access_rules_list_not_empty(rules)

        # Verify the created rule is in the list
        access_rule_verify.access_rule_in_list(crud_access_rule, rules)

    @allure.title("Удаление правила доступа")
    def test_access_rule_deletion(
        self, access_rule_steps, access_rule_verify, crud_access_rule, crud_account
    ):
        # Delete the access rule
        access_rule_steps.delete_access_rule(crud_access_rule)

        # Get access rules for the account
        rules = access_rule_steps.get_access_rules_by_account(crud_account)

        # Verify the deleted rule is not in the list
        access_rule_verify.access_rule_not_in_list(crud_access_rule, rules)

    @allure.title(
        "Создание правила доступа с выключенным аноном(аккаунт айди и провайдер кей айди одновременно)"
    )
    def test_create_access_rule_without_anon_invalid2(
        self,
        access_rule_steps,
        access_rule_verify,
        crud_account,
        crud_provider_api_key,
        provider_test,
    ):
        rule_data = {
            "account_id": crud_account.id,
            "name": "Invalid Account Rule",
            "provider_id": provider_test.id,
            "provider_api_key": crud_provider_api_key.id,
            "type": AccessRuleType.ANON_DISABLE.value,
        }
        access_rule_steps.create_access_rule(rule_data, expected_status_code=400)

    @allure.title(
        "Создание правила доступа с выключенным аноном(аккаунт айди и провайдер кей айди пустые)"
    )
    def test_create_access_rule_without_anon_invalid(
        self, access_rule_steps, access_rule_verify, crud_account, crud_provider_api_key
    ):
        rule_data = {
            "name": "Invalid Account Rule",
            "provider_api_key": crud_provider_api_key.id,
            "type": AccessRuleType.ANON_DISABLE.value,
        }
        access_rule_steps.create_access_rule(rule_data, expected_status_code=400)

    @allure.title("Создание правила доступа с key mapping(невалидные данные)")
    def test_create_access_rule_key_mapping_invalid(
        self, access_rule_steps, access_rule_verify, crud_account, crud_provider_api_key
    ):
        rule_data = {
            "account_id": crud_account.id,
            "name": "Invalid Account Rule",
            "provider_api_key": crud_provider_api_key.id,
            "type": AccessRuleType.KEY_MAPPING.value,
        }
        access_rule_steps.create_access_rule(rule_data, expected_status_code=400)

    @allure.title("Создание правила доступа с несуществующим аккаунтом")
    def test_create_access_rule_with_invalid_account(
        self, access_rule_steps, access_rule_verify
    ):
        # Try to create a rule with an invalid account ID
        rule_data = {
            "account_id": -1,
            "name": "Invalid Account Rule",
            "type": AccessRuleType.ANON_DISABLE.value,
        }
        access_rule_steps.create_access_rule(rule_data, expected_status_code=400)

    @allure.title("Создание правила доступа с неверным типом")
    def test_create_access_rule_with_invalid_type(
        self, access_rule_steps, access_rule_verify, crud_account
    ):
        # Try to create a rule with an invalid type
        rule_data = {
            "account_id": crud_account.id,
            "name": "Invalid Type Rule",
            "type": "invalid_type",
        }
        access_rule_steps.create_access_rule(rule_data, expected_status_code=400)

    @allure.title("Получение списка общих правил")
    def test_get_common_rules_list(
        self,
        access_rule_steps,
        access_rule_verify,
        provider_test,
        crud_provider_api_key,
    ):
        rule_data = {
            "name": "Valid Account Rule",
            "provider_id": provider_test.id,
            "provider_api_key": crud_provider_api_key.id,
            "type": AccessRuleType.ANON_DISABLE.value,
        }
        rule_id = access_rule_steps.create_access_rule(rule_data)
        created_rule = AccessRuleData(
            id=rule_id,
            account_id=None,
            name="Valid Account Rule",
            provider_id=provider_test.id,
            provider_api_key_id=crud_provider_api_key.id,
            type=AccessRuleType.ANON_DISABLE.value,
        )
        rules_list = access_rule_steps.get_common_access_rules()
        access_rule_verify.access_rule_in_list(created_rule, rules_list)
        access_rule_steps.delete_access_rule(created_rule)
