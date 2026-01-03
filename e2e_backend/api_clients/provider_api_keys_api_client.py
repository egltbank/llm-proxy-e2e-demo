import requests

from e2e_backend.api_clients.base_api_client import BaseAPIClient


class ProviderApiKeysApiClient(BaseAPIClient):
    def create_provider_api_key(
        self, provider_id: int, data: dict
    ) -> requests.Response:
        return self._send_request(
            "POST", f"/api/v1/providers/{provider_id}/keys", json=data
        )

    def update_provider_api_key(
        self, provider_id: int, data: dict
    ) -> requests.Response:
        return self._send_request(
            "PATCH", f"/api/v1/providers/{provider_id}/keys", json=data
        )

    def get_provider_api_keys_list(self, provider_id: int) -> requests.Response:
        return self._send_request("GET", f"/api/v1/providers/{provider_id}/keys/list")

    def delete_provider_api_key(
        self, provider_id: int, key_id: int
    ) -> requests.Response:
        return self._send_request(
            "DELETE", f"/api/v1/providers/{provider_id}/keys/{key_id}"
        )

    def block_provider_api_key(
        self, provider_id: int, key_id: int, block_info: dict
    ) -> requests.Response:
        return self._send_request(
            "PATCH",
            f"/api/v1/providers/{provider_id}/keys/{key_id}/block",
            json=block_info,
        )

    def unblock_provider_api_key(
        self, provider_id: int, key_id: int
    ) -> requests.Response:
        return self._send_request(
            "PATCH", f"/api/v1/providers/{provider_id}/keys/{key_id}/unblock"
        )
