import allure

from e2e_backend.schemas.pools_schemas import PoolData


class PoolSteps:
    def __init__(self, pools_api_client):
        self.client = pools_api_client

    @allure.step("Create pool")
    def create_pool(self, data: dict) -> int:
        response = self.client.create_pool(data)
        self.client.assert_status_code(response, 200)
        return self.client.parse_response(response).get("id")

    @allure.step("Update pool")
    def update_pool(self, data: dict) -> None:
        response = self.client.update_pool(data)
        self.client.assert_status_code(response, 200)

    @allure.step("Get pools list")
    def get_pools_list(self, limit: int = 50, offset: int = None) -> list[PoolData]:
        response = self.client.get_pools_list(limit, offset)
        self.client.assert_status_code(response, 200)
        return [PoolData(**p) for p in self.client.parse_response(response)]

    @allure.step("Get pool by ID")
    def get_pool(self, pool_id: int) -> PoolData:
        response = self.client.get_pool(pool_id)
        self.client.assert_status_code(response, 200)
        return PoolData(**self.client.parse_response(response))

    @allure.step("Delete pool")
    def delete_pool(self, pool: PoolData, expected_status_code: int = 200) -> None:
        response = self.client.delete_pool(pool.id)
        self.client.assert_status_code(response, expected_status_code)
