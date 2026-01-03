import requests

from e2e_backend.api_clients.base_api_client import BaseAPIClient


class AccessRulesApiClient(BaseAPIClient):
    def create_access_rule(self, data: dict) -> requests.Response:
        return self._send_request("POST", "/api/v1/access/rules", json=data)

    def get_access_rules_by_account(self, account_id: int) -> requests.Response:
        return self._send_request("GET", f"/api/v1/access/rules/accounts/{account_id}")

    def get_common_access_rules(
        self, limit: int, offset: int = None
    ) -> requests.Response:
        params = {"limit": limit}
        if offset is not None:
            params["offset"] = offset
        return self._send_request(
            "GET", "/api/v1/access/rules/list/commons", params=params
        )

    def delete_access_rule(self, rule_id: int) -> requests.Response:
        return self._send_request("DELETE", f"/api/v1/access/rules/{rule_id}")
