import requests

from e2e_backend.api_clients.base_api_client import BaseAPIClient


class AccountApiKeysApiClient(BaseAPIClient):
    def create_account_api_key(self, account_id: int, data: dict) -> requests.Response:
        return self._send_request(
            "POST", f"/api/v1/accounts/{account_id}/keys", json=data
        )

    def update_account_api_key(self, account_id: int, data: dict) -> requests.Response:
        return self._send_request(
            "PATCH", f"/api/v1/accounts/{account_id}/keys", json=data
        )

    def get_account_api_keys_list(self, account_id: int) -> requests.Response:
        return self._send_request("GET", f"/api/v1/accounts/{account_id}/keys/list")

    def get_account_api_key(self, account_id: int, key_id: int) -> requests.Response:
        return self._send_request("GET", f"/api/v1/accounts/{account_id}/keys/{key_id}")

    def delete_account_api_key(self, account_id: int, key_id: int) -> requests.Response:
        return self._send_request(
            "DELETE", f"/api/v1/accounts/{account_id}/keys/{key_id}"
        )

    def block_account_api_key(
        self, account_id: int, key_id: int, block_info: dict
    ) -> requests.Response:
        return self._send_request(
            "PATCH",
            f"/api/v1/accounts/{account_id}/keys/{key_id}/block",
            json=block_info,
        )

    def unblock_account_api_key(
        self, account_id: int, key_id: int
    ) -> requests.Response:
        return self._send_request(
            "PATCH", f"/api/v1/accounts/{account_id}/keys/{key_id}/unblock"
        )
