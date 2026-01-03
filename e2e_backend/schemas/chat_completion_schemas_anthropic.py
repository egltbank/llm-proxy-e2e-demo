from pydantic import BaseModel
from typing import List, Optional, Any, Dict


# ---- Content primitives ----
class TextContent(BaseModel):
    type: str = "text"
    text: str


class TextDelta(BaseModel):
    type: str = "text_delta"
    text: str


# ---- Usage info ----
class CacheCreation(BaseModel):
    ephemeral_5m_input_tokens: int = 0
    ephemeral_1h_input_tokens: int = 0


class AnthropicUsage(BaseModel):
    input_tokens: int
    output_tokens: int
    cache_creation_input_tokens: int = 0
    cache_read_input_tokens: int = 0
    cache_creation: Optional[CacheCreation] = None
    service_tier: Optional[str] = "standard"


class ChatCompletionResponseAnthropic(BaseModel):
    id: Optional[str] = None
    type: Optional[str] = None
    model: Optional[str] = None
    role: Optional[str] = None
    usage: Optional[AnthropicUsage] = None
    stop_reason: Optional[str] = None
    stop_sequence: Optional[str] = None

    content: Optional[List[TextContent]] = None
    index: Optional[int] = None
    delta: Optional[TextDelta] = None
    message: Optional[Dict[str, Any]] = None
    content_block: Optional[Dict[str, Any]] = None
