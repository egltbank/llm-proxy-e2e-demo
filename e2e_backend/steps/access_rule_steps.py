import allure

from e2e_backend.schemas.accounts_schemas import AccountData
from e2e_backend.schemas.access_rules_schemas import AccessRuleData


class AccessRuleSteps:
    def __init__(self, access_rules_api_client):
        self.client = access_rules_api_client

    @allure.step("Create access rule")
    def create_access_rule(self, data: dict, expected_status_code: int = 200) -> int:
        response = self.client.create_access_rule(data)
        self.client.assert_status_code(response, expected_status_code)
        return self.client.parse_response(response).get("id")

    @allure.step("Get access rules by account ID")
    def get_access_rules_by_account(self, account: AccountData) -> list[AccessRuleData]:
        response = self.client.get_access_rules_by_account(account.id)
        self.client.assert_status_code(response, 200)
        return [AccessRuleData(**r) for r in self.client.parse_response(response)]

    @allure.step("Get common access rules")
    def get_common_access_rules(
        self, limit: int = 50, offset: int = None, expected_status_code: int = 200
    ) -> list[AccessRuleData]:
        response = self.client.get_common_access_rules(limit, offset)
        self.client.assert_status_code(response, expected_status_code)
        return [AccessRuleData(**r) for r in self.client.parse_response(response)]

    @allure.step("Get access rule by ID")
    def get_access_rule(
        self, rule_id: int, expected_status_code: int = 200
    ) -> AccessRuleData:
        response = self.client.get_access_rule(rule_id)
        self.client.assert_status_code(response, expected_status_code)
        if expected_status_code == 200:
            return AccessRuleData(**self.client.parse_response(response))
        return response

    @allure.step("Delete access rule")
    def delete_access_rule(
        self, rule: AccessRuleData, expected_status_code: int = 200
    ) -> None:
        response = self.client.delete_access_rule(rule.id)
        self.client.assert_status_code(response, expected_status_code)
