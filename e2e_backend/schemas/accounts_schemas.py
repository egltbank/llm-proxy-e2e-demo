from pydantic import BaseModel


class AccountData(BaseModel):
    id: int
    name: str
    tenant: str
    pool_id: int | None = None
    description: str | None = None
    communication_channel: str | None = None
    communication_email: str | None = None
    type: int | None = None
