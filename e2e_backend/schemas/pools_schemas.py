from pydantic import BaseModel


class PoolData(BaseModel):
    id: int | None = None
    name: str
