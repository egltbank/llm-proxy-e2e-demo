import allure
from e2e_backend.schemas.proxy_records_schemas import ProxyRecordData
from e2e_backend.verify.verify_helpers import VerifyHelpers


class ProxyRecordsVerify:
    @allure.step("Verify proxy records data")
    def proxy_records_anon_headers(
        self,
        proxy_records: ProxyRecordData,
        mask_critical_data: str,
        unmask_critical_data: str,
    ):
        VerifyHelpers.verify_field_equality(
            proxy_records.request.headers.X_Proxy_Mask_Critical_Data,
            mask_critical_data,
            "X_Proxy_Mask_Critical_Data",
        )
        VerifyHelpers.verify_field_equality(
            proxy_records.request.headers.X_Proxy_Unmask_Critical_Data,
            unmask_critical_data,
            "X_Proxy_Unmask_Critical_Data",
        )
