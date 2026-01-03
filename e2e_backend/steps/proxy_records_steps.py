import time

import allure

from e2e_backend.schemas.proxy_records_schemas import ProxyRecordData


class ProxyRecordsSteps:
    def __init__(self, proxy_records_api_client):
        self.client = proxy_records_api_client

    def get_proxy_records(self) -> ProxyRecordData:
        start_time = time.time()
        _timeout = 10
        proxy_record_success = False
        proxy_records = None
        while time.time() - start_time < _timeout:
            response = self.client.get_proxy_records()
            self.client.assert_status_code(response, 200)

            # Parse the response and handle None/invalid data case
            parsed_response = self.client.parse_response(response)
            if parsed_response is None or not isinstance(parsed_response, dict):
                print(
                    f"Warning: parse_response returned invalid data: {parsed_response}, retrying..."
                )
                time.sleep(1)
                continue

            try:
                proxy_records = ProxyRecordData(**parsed_response)
                if proxy_records.request.headers.X_Proxy_Mask_Critical_Data is not None:
                    proxy_record_success = True
                    break
            except (TypeError, ValueError) as e:
                print(f"Warning: Failed to create ProxyRecordData from response: {e}")
                print(f"Parsed response: {parsed_response}")
                time.sleep(1)
                continue

            time.sleep(1)

        if not proxy_record_success:
            raise Exception("Proxy records was not updated within 10 seconds timeout")
        else:
            return proxy_records

    @allure.step("Delete proxy records")
    def delete_proxy_records(self, expected_status_code: int = 200) -> None:
        response = self.client.delete_proxy_records()
        self.client.assert_status_code(response, expected_status_code)
