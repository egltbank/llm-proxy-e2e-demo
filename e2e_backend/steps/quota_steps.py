import allure

from e2e_backend.schemas.accounts_schemas import AccountData
from e2e_backend.schemas.quotas_schemas import QuotaData


class QuotaSteps:
    def __init__(self, quotas_api_client):
        self.client = quotas_api_client

    @allure.step("Create quota")
    def create_quota(self, data: dict, expected_status_code: int = 200) -> int:
        response = self.client.create_quota(data)
        self.client.assert_status_code(response, expected_status_code)
        return self.client.parse_response(response).get("id")

    @allure.step("Update quota")
    def update_quota(self, data: dict, expected_status_code: int = 200) -> None:
        response = self.client.update_quota(data)
        self.client.assert_status_code(response, expected_status_code)

    @allure.step("Get quotas by account ID")
    def get_quotas_by_account(self, account: AccountData) -> list[QuotaData]:
        response = self.client.get_quotas_by_account(account.id)
        self.client.assert_status_code(response, 200)
        return [QuotaData(**q) for q in self.client.parse_response(response)]

    @allure.step("Get quota by ID")
    def get_quota(self, quota: QuotaData, expected_status_code: int = 200) -> QuotaData:
        response = self.client.get_quota(quota.id)
        self.client.assert_status_code(response, expected_status_code)
        if expected_status_code == 200:
            return QuotaData(**self.client.parse_response(response))
        return response

    @allure.step("Delete quota")
    def delete_quota(self, quota: QuotaData, expected_status_code: int = 200) -> None:
        response = self.client.delete_quota(quota.id)
        self.client.assert_status_code(response, expected_status_code)

    @allure.step("Block quota")
    def block_quota(self, quota: QuotaData, block_info: dict) -> None:
        response = self.client.block_quota(quota.id, block_info)
        self.client.assert_status_code(response, 200)

    @allure.step("Unblock quota")
    def unblock_quota(self, quota: QuotaData) -> None:
        response = self.client.unblock_quota(quota.id)
        self.client.assert_status_code(response, 200)
