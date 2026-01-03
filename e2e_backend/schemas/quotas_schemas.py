from pydantic import BaseModel


class QuotaData(BaseModel):
    id: int
    account_id: int
    model_id: int
    tpm: int
    type: int | None = None
    block_reason: str | None = None
    blocked_until: str | None = None
