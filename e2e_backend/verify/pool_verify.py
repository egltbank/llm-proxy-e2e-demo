import allure
from e2e_backend.schemas.pools_schemas import PoolData
from e2e_backend.verify.verify_helpers import VerifyHelpers


class PoolVerify:
    @allure.step("Verify pool data")
    def pool_data(self, actual_pool: PoolData, expected_pool: PoolData):
        VerifyHelpers.verify_field_equality(
            actual_pool.name, expected_pool.name, "Name"
        )

    @allure.step("Verify pool in list")
    def pool_in_list(self, expected_pool: PoolData, pools: list[PoolData]):
        VerifyHelpers.verify_item_in_list(expected_pool, pools, "name")

    @allure.step("Verify pool not in list")
    def pool_not_in_list(self, pool: PoolData, pools: list[PoolData]):
        VerifyHelpers.verify_item_not_in_list(pool, pools, "name")
