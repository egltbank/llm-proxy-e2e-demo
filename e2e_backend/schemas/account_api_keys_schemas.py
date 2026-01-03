from pydantic import BaseModel


class AccountApiKeyData(BaseModel):
    id: int
    account_id: int
    created_at: str
    name: str
    description: str
    block_reason: str | None = None
    blocked_until: str | None = None


class AccountApiKeyCreateResponse(BaseModel):
    id: int
    wrap_token: str
