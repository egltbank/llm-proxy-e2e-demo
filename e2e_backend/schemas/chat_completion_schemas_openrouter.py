from pydantic import BaseModel
from typing import List, Optional, Any


class ChatMessage(BaseModel):
    role: str
    content: str
    refusal: Optional[str] = None
    reasoning: Optional[str] = None


class ChatDelta(BaseModel):
    role: Optional[str] = None
    content: Optional[str] = None
    refusal: Optional[str] = None
    reasoning: Optional[str] = None


class PromptTokensDetails(BaseModel):
    cached_tokens: int
    audio_tokens: int


class CompletionTokensDetails(BaseModel):
    reasoning_tokens: int


class UsageInfo(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    prompt_tokens_details: Optional[PromptTokensDetails] = None
    completion_tokens_details: Optional[CompletionTokensDetails] = None


class ChatChoice(BaseModel):
    index: int
    message: Optional[ChatMessage] = None
    delta: Optional[ChatDelta] = None
    logprobs: Optional[Any] = None
    finish_reason: Optional[str] = None
    native_finish_reason: Optional[str] = None


class ChatCompletionResponseOpenrouter(BaseModel):
    id: str
    provider: str
    model: str
    object: str
    created: int
    choices: List[ChatChoice]
    system_fingerprint: Optional[str] = None
    usage: Optional[UsageInfo] = None
