import requests

from e2e_backend.api_clients.base_api_client import BaseAPIClient


class PoolsApiClient(BaseAPIClient):
    def create_pool(self, data: dict) -> requests.Response:
        return self._send_request("POST", "/api/v1/pools", json=data)

    def update_pool(self, data: dict) -> requests.Response:
        return self._send_request("PATCH", "/api/v1/pools", json=data)

    def get_pools_list(self, limit: int, offset: int = None) -> requests.Response:
        params = {"limit": limit}
        if offset is not None:
            params["offset"] = offset
        return self._send_request("GET", "/api/v1/pools/list", params=params)

    def get_pool(self, pool_id: int) -> requests.Response:
        return self._send_request("GET", f"/api/v1/pools/{pool_id}")

    def delete_pool(self, pool_id: int) -> requests.Response:
        return self._send_request("DELETE", f"/api/v1/pools/{pool_id}")
