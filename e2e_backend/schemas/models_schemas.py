from pydantic import BaseModel


class ModelData(BaseModel):
    provider_id: int = None
    name: str
    url: str
    context_length: int
    max_tpm: int
    default_tpm: int
    id: int
    criticality_level: str
    block_reason: str
    blocked_until: str | None = None
    description: str | None = None
