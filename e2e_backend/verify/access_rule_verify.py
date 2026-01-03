import allure
from e2e_backend.schemas.access_rules_schemas import AccessRuleData
from e2e_backend.verify.verify_helpers import VerifyHelpers


class AccessRuleVerify:
    @allure.step("Verify access rule data")
    def access_rule_data(
        self, actual_rule: AccessRuleData, expected_rule: AccessRuleData
    ):
        VerifyHelpers.verify_field_equality(
            actual_rule.name, expected_rule.name, "Name"
        )
        VerifyHelpers.verify_field_equality(
            actual_rule.account_id, expected_rule.account_id, "Account ID"
        )
        VerifyHelpers.verify_field_equality(
            actual_rule.type, expected_rule.type, "Type"
        )
        VerifyHelpers.verify_field_equality_if_not_none(
            actual_rule.provider_id, expected_rule.provider_id, "Provider ID"
        )
        VerifyHelpers.verify_field_equality_if_not_none(
            actual_rule.provider_api_key_id,
            expected_rule.provider_api_key_id,
            "Provider API Key ID",
        )

    @allure.step("Verify access rule in list")
    def access_rule_in_list(
        self, expected_rule: AccessRuleData, rules: list[AccessRuleData]
    ):
        actual_rule = next((r for r in rules if r.id == expected_rule.id), None)
        assert (
            actual_rule is not None
        ), f"Access rule with ID '{expected_rule.id}' not found in list"

    @allure.step("Verify access rule not in list")
    def access_rule_not_in_list(
        self, rule: AccessRuleData, rules: list[AccessRuleData]
    ):
        assert all(
            r.id != rule.id for r in rules
        ), f"Access rule with ID '{rule.id}' found in list"

    @allure.step("Verify access rules list is not empty")
    def access_rules_list_not_empty(self, rules_list: list[AccessRuleData]):
        assert len(rules_list) > 0, "Access rules list should not be empty"
