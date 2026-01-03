import allure


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Admin API")
@allure.suite("Пулы")
class TestPools:
    @allure.title("Создание и получение пула из списка")
    def test_pool_creation(self, pool_steps, pool_verify, crud_pool):
        pools_list = pool_steps.get_pools_list()
        pool_verify.pool_in_list(crud_pool, pools_list)

    @allure.title("Обновление и получение пула по id")
    def test_pool_update(self, pool_steps, pool_verify, crud_pool):
        update_data = {"id": crud_pool.id, "name": "Updated CRUD Pool"}
        pool_steps.update_pool(update_data)
        updated_pool = pool_steps.get_pool(crud_pool.id)
        pool_verify.pool_data(
            actual_pool=updated_pool,
            expected_pool=crud_pool.model_copy(update=update_data),
        )

    @allure.title("Удаление пула")
    def test_pool_deletion(self, pool_steps, pool_verify, crud_pool):
        pool_steps.delete_pool(crud_pool)
        pool_steps.delete_pool(crud_pool, expected_status_code=400)
