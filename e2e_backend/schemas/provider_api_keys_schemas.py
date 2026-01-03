from pydantic import BaseModel


class ProviderApiKeyData(BaseModel):
    id: int
    provider_id: int
    api_key: str
    pool_id: int
    url: str
    block_reason: str | None = None
    blocked_until: str | None = None
