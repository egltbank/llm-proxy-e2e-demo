from pydantic import BaseModel


class ProviderData(BaseModel):
    id: int
    name: str
    check_pd: bool
    is_disabled: bool
