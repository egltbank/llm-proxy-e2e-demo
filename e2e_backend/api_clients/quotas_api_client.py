import requests

from e2e_backend.api_clients.base_api_client import BaseAPIClient


class QuotasApiClient(BaseAPIClient):
    def create_quota(self, data: dict) -> requests.Response:
        return self._send_request("POST", "/api/v1/accounts/quotas", json=data)

    def update_quota(self, data: dict) -> requests.Response:
        return self._send_request("PATCH", "/api/v1/accounts/quotas", json=data)

    def get_quotas_by_account(self, account_id: int) -> requests.Response:
        return self._send_request(
            "GET", f"/api/v1/accounts/quotas/accounts/{account_id}"
        )

    def get_quota(self, quota_id: int) -> requests.Response:
        return self._send_request("GET", f"/api/v1/accounts/quotas/{quota_id}")

    def delete_quota(self, quota_id: int) -> requests.Response:
        return self._send_request("DELETE", f"/api/v1/accounts/quotas/{quota_id}")

    def block_quota(self, quota_id: int, block_info: dict) -> requests.Response:
        return self._send_request(
            "PATCH", f"/api/v1/accounts/quotas/{quota_id}/block", json=block_info
        )

    def unblock_quota(self, quota_id: int) -> requests.Response:
        return self._send_request(
            "PATCH", f"/api/v1/accounts/quotas/{quota_id}/unblock"
        )
