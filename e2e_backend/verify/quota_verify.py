import allure
from e2e_backend.schemas.quotas_schemas import QuotaData
from e2e_backend.verify.verify_helpers import VerifyHelpers


class QuotaVerify:
    @allure.step("Verify quota data")
    def quota_data(self, actual_quota: QuotaData, expected_quota: QuotaData):
        VerifyHelpers.verify_field_equality(
            actual_quota.account_id, expected_quota.account_id, "Account ID"
        )
        VerifyHelpers.verify_field_equality(
            actual_quota.model_id, expected_quota.model_id, "Model ID"
        )
        VerifyHelpers.verify_field_equality(actual_quota.tpm, expected_quota.tpm, "TPM")
        VerifyHelpers.verify_field_equality_if_not_none(
            actual_quota.type, expected_quota.type, "Type"
        )

    @allure.step("Verify quota in list")
    def quota_in_list(self, expected_quota: QuotaData, quotas: list[QuotaData]):
        VerifyHelpers.verify_item_in_list(expected_quota, quotas, "id")

    @allure.step("Verify quota not in list")
    def quota_not_in_list(self, quota: QuotaData, quotas: list[QuotaData]):
        VerifyHelpers.verify_item_not_in_list(quota, quotas, "id")

    @allure.step("Verify quotas list is not empty")
    def quotas_list_not_empty(self, quotas_list: list[QuotaData]):
        VerifyHelpers.verify_list_not_empty(quotas_list, "Quotas list")

    @allure.step("Verify quota is blocked")
    def quota_is_blocked(self, quota: QuotaData, block_data: dict):
        VerifyHelpers.verify_item_is_blocked(quota, block_data)

    @allure.step("Verify quota is not blocked")
    def quota_is_not_blocked(self, quota: QuotaData):
        VerifyHelpers.verify_item_is_not_blocked(quota, block_reason_empty_check=True)
