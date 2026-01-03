import requests

from e2e_backend.api_clients.base_api_client import BaseAPIClient


class ProvidersApiClient(BaseAPIClient):
    def update_provider(self, data: dict) -> requests.Response:
        return self._send_request("PATCH", "/api/v1/providers", json=data)

    def get_providers_list(self) -> requests.Response:
        return self._send_request("GET", "/api/v1/providers/list")

    def get_provider(self, provider_id: int) -> requests.Response:
        return self._send_request("GET", f"/api/v1/providers/{provider_id}")
