import allure

from e2e_backend.schemas.accounts_schemas import AccountData


class AccountSteps:
    def __init__(self, accounts_api_client):
        self.client = accounts_api_client

    @allure.step("Create account")
    def create_account(self, data: dict, expected_status_code: int = 200) -> int:
        response = self.client.create_account(data)
        self.client.assert_status_code(response, expected_status_code)
        return self.client.parse_response(response).get("id")

    @allure.step("Update account")
    def update_account(self, data: dict) -> None:
        response = self.client.update_account(data)
        self.client.assert_status_code(response, 200)

    @allure.step("Get accounts list")
    def get_accounts_list(
        self, limit: int = 50, offset: int = None, tenant: str = None
    ) -> list[AccountData]:
        response = self.client.get_accounts_list(limit, offset, tenant)
        self.client.assert_status_code(response, 200)
        return [AccountData(**a) for a in self.client.parse_response(response)]

    @allure.step("Get account by ID")
    def get_account(self, account_id: int) -> AccountData:
        response = self.client.get_account(account_id)
        self.client.assert_status_code(response, 200)
        return AccountData(**self.client.parse_response(response))

    @allure.step("Delete account")
    def delete_account(
        self, account: AccountData, expected_status_code: int = 200
    ) -> None:
        response = self.client.delete_account(account.id)
        self.client.assert_status_code(response, expected_status_code)
