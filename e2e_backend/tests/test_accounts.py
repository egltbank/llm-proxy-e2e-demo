import allure


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Admin API")
@allure.suite("Аккаунты")
class TestAccounts:
    @allure.title("Создание и получение аккаунта из списка")
    def test_account_creation(self, account_steps, account_verify, crud_account):
        accounts_list = account_steps.get_accounts_list(tenant=crud_account.tenant)
        account_verify.account_in_list(crud_account, accounts_list)

    @allure.title("Валидация имени аккаунта")
    def test_account_creation_validate(self, account_steps, account_verify, crud_pool):
        account_request_data = {
            "name": "Invalid account name",
            "tenant": "autotests",
            "description": "Test account for CRUD autotests",
            "pool_id": crud_pool.id,
            "communication_channel": "llm-qa",
            "communication_email": "test@example.com",
        }

        account_steps.create_account(account_request_data, expected_status_code=400)

    @allure.title("Обновление и получение аккаунта по id")
    def test_account_update(
        self, account_steps, account_verify, crud_account, crud_pool
    ):
        update_data = {
            "id": crud_account.id,
            "description": "Updated test account for CRUD autotests",
            "communication_channel": "llm-qa-test",
            "communication_email": "updated@example.com",
            "pool_id": crud_pool.id,
        }
        account_steps.update_account(update_data)
        updated_account = account_steps.get_account(crud_account.id)
        account_verify.account_data(
            actual_account=updated_account,
            expected_account=crud_account.model_copy(update=update_data),
        )

    @allure.title("Удаление аккаунта")
    def test_account_deletion(self, account_steps, account_verify, crud_account):
        account_steps.delete_account(crud_account)
        account_steps.delete_account(crud_account, expected_status_code=400)
