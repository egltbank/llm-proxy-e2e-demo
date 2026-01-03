import allure

from e2e_backend.schemas.models_schemas import ModelData


class ModelSteps:
    def __init__(self, models_api_client):
        self.client = models_api_client

    @allure.step("Create model")
    def create_model(self, data: dict) -> int:
        response = self.client.create_model(data)
        self.client.assert_status_code(response, 200)
        return self.client.parse_response(response).get("id")

    @allure.step("Update model")
    def update_model(self, data: dict) -> None:
        response = self.client.update_model(data)
        self.client.assert_status_code(response, 200)

    @allure.step("Get models list")
    def get_models_list(self, limit: int = 250, offset: int = None) -> list[ModelData]:
        response = self.client.get_models_list(limit, offset)
        self.client.assert_status_code(response, 200)
        return [ModelData(**m) for m in self.client.parse_response(response)]

    @allure.step("Get model by ID")
    def get_model(self, model_id: int) -> ModelData:
        response = self.client.get_model(model_id)
        self.client.assert_status_code(response, 200)
        return ModelData(**self.client.parse_response(response))

    @allure.step("Delete model")
    def delete_model(self, model: ModelData, expected_status_code: int = 200) -> None:
        response = self.client.delete_model(model.id)
        self.client.assert_status_code(response, expected_status_code)

    @allure.step("Block model")
    def block_model(self, model: ModelData, block_info: dict) -> None:
        response = self.client.block_model(model.id, block_info)
        self.client.assert_status_code(response, 200)

    @allure.step("Unblock model")
    def unblock_model(self, model: ModelData) -> None:
        response = self.client.unblock_model(model.id)
        self.client.assert_status_code(response, 200)
