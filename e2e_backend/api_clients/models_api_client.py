import requests

from e2e_backend.api_clients.base_api_client import BaseAPIClient


class ModelsApiClient(BaseAPIClient):
    def create_model(self, data: dict) -> requests.Response:
        return self._send_request("POST", "/api/v1/models", json=data)

    def update_model(self, data: dict) -> requests.Response:
        return self._send_request("PATCH", "/api/v1/models", json=data)

    def get_models_list(self, limit: int, offset: int = None) -> requests.Response:
        params = {"limit": limit}
        if offset is not None:
            params["offset"] = offset
        return self._send_request("GET", "/api/v1/models/list", params=params)

    def get_model(self, model_id: int) -> requests.Response:
        return self._send_request("GET", f"/api/v1/models/{model_id}")

    def delete_model(self, model_id: int) -> requests.Response:
        return self._send_request("DELETE", f"/api/v1/models/{model_id}")

    def block_model(self, model_id: int, block_info: dict) -> requests.Response:
        return self._send_request(
            "PATCH", f"/api/v1/models/{model_id}/block", json=block_info
        )

    def unblock_model(self, model_id: int) -> requests.Response:
        return self._send_request("PATCH", f"/api/v1/models/{model_id}/unblock")
