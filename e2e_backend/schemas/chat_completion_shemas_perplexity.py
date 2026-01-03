from pydantic import BaseModel
from typing import List, Optional


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatDelta(BaseModel):
    role: str
    content: str


class ChatChoice(BaseModel):
    index: int
    finish_reason: Optional[str] = None
    message: ChatMessage
    delta: ChatDelta


class UsageInfo(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    search_context_size: str
    cost: Optional[dict] = None


class SearchResult(BaseModel):
    title: str
    url: str
    date: Optional[str] = None
    last_updated: Optional[str] = None


class PromptFilterResult(BaseModel):
    content_filter_results: dict


class ChatCompletionResponsePerplexity(BaseModel):
    id: str
    model: str
    object: str
    created: int
    choices: List[ChatChoice]
    usage: UsageInfo
    citations: List[str]
    search_results: List[SearchResult]
    provider: Optional[str] = None
    system_fingerprint: Optional[str] = None
    service_tier: Optional[str] = None
    prompt_filter_results: Optional[List[PromptFilterResult]] = None
