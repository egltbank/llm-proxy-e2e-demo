from datetime import datetime, timedelta, timezone
import allure


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Admin API")
@allure.suite("Модели")
class TestModels:
    @allure.title("Создание и получение модели из списка")
    def test_model_creation(self, model_steps, model_verify, crud_model):
        models_list = model_steps.get_models_list()
        model_verify.model_in_list(crud_model, models_list)

    @allure.title("Обновление и получение модели по id")
    def test_model_update(self, model_steps, model_verify, crud_model):
        update_data = {
            "id": crud_model.id,
            "name": "CRUD Model updated",
            "description": "CRUD workflow autotest model updated",
            "criticality_level": "ZERO",
            "default_tpm": 100,
            "max_tpm": 200,
            "context_length": 1000,
            "type": "COMPLETIONS",
        }
        model_steps.update_model(update_data)
        updated_model = model_steps.get_model(crud_model.id)
        model_verify.model_data(
            actual_model=updated_model,
            expected_model=crud_model.model_copy(update=update_data),
        )

    @allure.title("Блокировка и разблокировка модели")
    def test_model_block_and_unblock(self, model_steps, model_verify, crud_model):
        future_time = datetime.now(timezone.utc) + timedelta(minutes=1000)
        block_data = {
            "block_reason": "test",
            "blocked_until": future_time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        model_steps.block_model(crud_model, block_data)
        blocked_model = model_steps.get_model(crud_model.id)
        model_verify.model_is_blocked(blocked_model, block_data)

        model_steps.unblock_model(crud_model)
        unblocked_model = model_steps.get_model(crud_model.id)
        model_verify.model_is_not_blocked(unblocked_model)

    @allure.title("Удаление модели")
    def test_model_deletion(self, model_steps, model_verify, crud_model):
        model_steps.delete_model(crud_model)
        model_steps.delete_model(crud_model, expected_status_code=400)
