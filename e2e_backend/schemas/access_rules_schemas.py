from pydantic import BaseModel
from enum import Enum


class AccessRuleType(str, Enum):
    ANON_DISABLE = "anon_disable"
    KEY_MAPPING = "key_mapping"


class AccessRuleData(BaseModel):
    id: int
    account_id: int | None
    name: str
    provider_id: int
    provider_api_key_id: int | None
    type: str
