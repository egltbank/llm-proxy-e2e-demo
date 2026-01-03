import requests

from e2e_backend.api_clients.base_api_client import BaseAPIClient


class ProxyRecordsApiClient(BaseAPIClient):
    def get_proxy_records(self) -> requests.Response:
        return self._send_request("GET", "/api/v1/proxy/records")

    def delete_proxy_records(self) -> requests.Response:
        return self._send_request("DELETE", "/api/v1/proxy/records")
