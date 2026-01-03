from pydantic import BaseModel
from typing import List, Optional, Any


class ChatMessage(BaseModel):
    role: str
    content: Optional[str] = None
    refusal: Optional[str] = None
    annotations: Optional[List[Any]] = None


class ChatDelta(BaseModel):
    role: Optional[str] = None
    content: Optional[str] = None
    refusal: Optional[str] = None


class PromptTokensDetails(BaseModel):
    cached_tokens: int
    audio_tokens: int


class CompletionTokensDetails(BaseModel):
    reasoning_tokens: int
    audio_tokens: int
    accepted_prediction_tokens: int
    rejected_prediction_tokens: int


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


class ChatCompletionResponseOpenAI(BaseModel):
    id: str
    object: str
    created: int
    model: str
    choices: List[ChatChoice]
    usage: Optional[UsageInfo] = None
    service_tier: Optional[str] = None
    system_fingerprint: Optional[str] = None
    obfuscation: Optional[str] = None
