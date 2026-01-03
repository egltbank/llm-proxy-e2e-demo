import allure
from e2e_backend.schemas.accounts_schemas import AccountData
from e2e_backend.verify.verify_helpers import VerifyHelpers


class AccountVerify:
    @allure.step("Verify account data")
    def account_data(self, actual_account: AccountData, expected_account: AccountData):
        VerifyHelpers.verify_field_equality(
            actual_account.name, expected_account.name, "Name"
        )
        VerifyHelpers.verify_field_equality(
            actual_account.tenant, expected_account.tenant, "Tenant"
        )
        VerifyHelpers.verify_field_equality(
            actual_account.description, expected_account.description, "Description"
        )
        VerifyHelpers.verify_field_equality(
            actual_account.pool_id, expected_account.pool_id, "Pool ID"
        )
        VerifyHelpers.verify_field_equality(
            actual_account.communication_channel,
            expected_account.communication_channel,
            "Communication channel",
        )
        VerifyHelpers.verify_field_equality(
            actual_account.communication_email,
            expected_account.communication_email,
            "Communication email",
        )

    @allure.step("Verify account in list")
    def account_in_list(
        self, expected_account: AccountData, accounts: list[AccountData]
    ):
        VerifyHelpers.verify_item_in_list(expected_account, accounts, "name")

    @allure.step("Verify account not in list")
    def account_not_in_list(self, account: AccountData, accounts: list[AccountData]):
        VerifyHelpers.verify_item_not_in_list(account, accounts, "name")
