from pydantic import BaseModel
from typing import List, Optional, Any


class ChatMessage(BaseModel):
    role: str
    content: str
    tool_calls: List[Any]


class ChatDelta(BaseModel):
    content: Optional[str] = None
    role: Optional[str] = None
    tool_calls: Optional[List[Any]] = None


class ChatChoice(BaseModel):
    index: int
    message: Optional[ChatMessage] = None
    delta: Optional[ChatDelta] = None
    logprobs: Optional[Any] = None
    finish_reason: Optional[str]
    stop_reason: Optional[str] = None


class UsageInfo(BaseModel):
    prompt_tokens: int
    total_tokens: int
    completion_tokens: int
    prompt_tokens_details: Optional[Any] = None


class ChatCompletionResponseTgpt(BaseModel):
    id: str
    object: str
    created: int
    model: str
    choices: List[ChatChoice]
    usage: Optional[UsageInfo] = None
    prompt_logprobs: Optional[Any] = None
