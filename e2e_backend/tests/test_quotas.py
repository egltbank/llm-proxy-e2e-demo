from datetime import datetime, timedelta, timezone
import allure

from e2e_backend.schemas.quotas_schemas import QuotaData


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Admin API")
@allure.suite("Квоты")
class TestQuotas:
    @allure.title("Создание и получение квоты из списка по аккаунту")
    def test_get_quotas_by_account(
        self, quota_steps, quota_verify, crud_quota, crud_account
    ):
        # Get quotas for the account
        quotas = quota_steps.get_quotas_by_account(crud_account)

        # Verify the list is not empty
        quota_verify.quotas_list_not_empty(quotas)

        # Verify the created quota is in the list
        quota_verify.quota_in_list(crud_quota, quotas)

    @allure.title("Получение квоты по ID")
    def test_get_quota_by_id(self, quota_steps, quota_verify, crud_quota):
        quota = quota_steps.get_quota(crud_quota)
        quota_verify.quota_data(quota, crud_quota)

    @allure.title("Обновление квоты")
    def test_quota_update(self, quota_steps, quota_verify, crud_quota):
        update_data = {
            "id": crud_quota.id,
            "account_id": crud_quota.account_id,
            "tpm": 200,
        }
        quota_steps.update_quota(update_data)

        # Get the updated quota
        updated_quota = quota_steps.get_quota(crud_quota)

        # Verify the update
        quota_verify.quota_data(
            actual_quota=updated_quota,
            expected_quota=crud_quota.model_copy(update=update_data),
        )

    @allure.title("Блокировка и разблокировка квоты")
    def test_quota_block_and_unblock(self, quota_steps, quota_verify, crud_quota):
        future_time = datetime.now(timezone.utc) + timedelta(minutes=1000)
        block_data = {
            "block_reason": "test",
            "blocked_until": future_time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        quota_steps.block_quota(crud_quota, block_data)
        blocked_quota = quota_steps.get_quota(crud_quota)
        quota_verify.quota_is_blocked(blocked_quota, block_data)

        quota_steps.unblock_quota(crud_quota)
        unblocked_quota = quota_steps.get_quota(crud_quota)
        quota_verify.quota_is_not_blocked(unblocked_quota)

    @allure.title("Удаление квоты")
    def test_quota_deletion(self, quota_steps, quota_verify, crud_quota, crud_account):
        # Delete the quota
        quota_steps.delete_quota(crud_quota)

        # Try to get the deleted quota (should fail)
        quota_steps.get_quota(crud_quota, expected_status_code=400)

        # Get quotas for the account
        quotas = quota_steps.get_quotas_by_account(crud_account)

        # Verify the deleted quota is not in the list
        quota_verify.quota_not_in_list(crud_quota, quotas)

    @allure.title("Получение квоты с несуществующим ID")
    def test_get_quota_with_invalid_id(
        self, quota_steps, quota_verify, crud_account, crud_model
    ):
        invalid_quota = QuotaData(
            id=999999, account_id=crud_account.id, model_id=crud_model.id, tpm=100
        )
        # Try to get a quota with an invalid ID
        quota_steps.get_quota(invalid_quota, expected_status_code=400)

    @allure.title("Обновление квоты с несуществующим ID")
    def test_update_quota_with_invalid_id(
        self, quota_steps, quota_verify, crud_account
    ):
        # Try to update a quota with an invalid ID
        update_data = {"id": 999999, "account_id": crud_account.id, "tpm": 200}
        quota_steps.update_quota(update_data, expected_status_code=400)

    @allure.title("Создание квоты с несуществующим аккаунтом")
    def test_create_quota_with_invalid_account(
        self, quota_steps, quota_verify, crud_model
    ):
        # Try to create a quota with an invalid account ID
        quota_data = {"account_id": 999999, "model_id": crud_model.id, "tpm": 100}
        quota_steps.create_quota(quota_data, expected_status_code=400)

    @allure.title("Создание квоты с несуществующей моделью")
    def test_create_quota_with_invalid_model(
        self, quota_steps, quota_verify, crud_account
    ):
        # Try to create a quota with an invalid model ID
        quota_data = {"account_id": crud_account.id, "model_id": 999999, "tpm": 100}
        quota_steps.create_quota(quota_data, expected_status_code=400)
