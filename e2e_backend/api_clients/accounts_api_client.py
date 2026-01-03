import requests

from e2e_backend.api_clients.base_api_client import BaseAPIClient


class AccountsApiClient(BaseAPIClient):
    def create_account(self, data: dict) -> requests.Response:
        return self._send_request("POST", "/api/v1/accounts", json=data)

    def update_account(self, data: dict) -> requests.Response:
        return self._send_request("PATCH", "/api/v1/accounts", json=data)

    def get_accounts_list(
        self, limit: int, offset: int = None, tenant: str = None
    ) -> requests.Response:
        params = {"limit": limit}
        if offset is not None:
            params["offset"] = offset

        if tenant is not None:
            return self._send_request(
                "GET", f"/api/v1/accounts/tenants/{tenant}/list", params=params
            )
        else:
            return self._send_request("GET", "/api/v1/accounts/list", params=params)

    def get_account(self, account_id: int) -> requests.Response:
        return self._send_request("GET", f"/api/v1/accounts/{account_id}")

    def delete_account(self, account_id: int) -> requests.Response:
        return self._send_request("DELETE", f"/api/v1/accounts/{account_id}")
