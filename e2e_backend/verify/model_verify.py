import allure
from e2e_backend.schemas.models_schemas import ModelData
from e2e_backend.verify.verify_helpers import VerifyHelpers


class ModelVerify:
    @allure.step("Verify model data")
    def model_data(self, actual_model: ModelData, expected_model: ModelData):
        VerifyHelpers.verify_field_equality(
            actual_model.name, expected_model.name, "Name"
        )
        VerifyHelpers.verify_field_equality(
            actual_model.description, expected_model.description, "Description"
        )
        VerifyHelpers.verify_field_equality(
            actual_model.criticality_level,
            expected_model.criticality_level,
            "Criticality level",
        )
        VerifyHelpers.verify_field_equality(
            actual_model.default_tpm, expected_model.default_tpm, "Default tpm"
        )
        VerifyHelpers.verify_field_equality(
            actual_model.context_length, expected_model.context_length, "Context length"
        )
        VerifyHelpers.verify_field_equality(
            actual_model.max_tpm, expected_model.max_tpm, "Max tpm"
        )
        VerifyHelpers.verify_field_equality(
            actual_model.provider_id, expected_model.provider_id, "Provider id"
        )
        VerifyHelpers.verify_field_equality(
            actual_model.provider_id, expected_model.provider_id, "type"
        )

    @allure.step("Verify model in list")
    def model_in_list(self, expected_model: ModelData, models: list[ModelData]):
        VerifyHelpers.verify_item_in_list(expected_model, models, "name")

    @allure.step("Verify model not in list")
    def model_not_in_list(self, model: ModelData, models: list[ModelData]):
        VerifyHelpers.verify_item_not_in_list(model, models, "name")

    @allure.step("Verify model is blocked")
    def model_is_blocked(self, model: ModelData, block_data: dict):
        VerifyHelpers.verify_item_is_blocked(model, block_data)

    @allure.step("Verify model is not blocked")
    def model_is_not_blocked(self, model: ModelData):
        VerifyHelpers.verify_item_is_not_blocked(model, block_reason_empty_check=True)
