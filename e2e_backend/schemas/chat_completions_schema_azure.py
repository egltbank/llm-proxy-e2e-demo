from pydantic import BaseModel
from typing import List, Optional, Any


class ContentFilterResult(BaseModel):
    filtered: bool
    severity: str


class JailbreakFilterResult(BaseModel):
    filtered: bool
    detected: bool


class ContentFilterResults(BaseModel):
    hate: ContentFilterResult
    self_harm: ContentFilterResult
    sexual: ContentFilterResult
    violence: ContentFilterResult
    jailbreak: Optional[JailbreakFilterResult] = None


class PromptFilterResults(BaseModel):
    prompt_index: int
    content_filter_results: ContentFilterResults


# Token details models
class CompletionTokensDetails(BaseModel):
    accepted_prediction_tokens: int
    audio_tokens: int
    reasoning_tokens: int
    rejected_prediction_tokens: int


class PromptTokensDetails(BaseModel):
    audio_tokens: int
    cached_tokens: int


class AzureUsageInfo(BaseModel):
    completion_tokens: int
    completion_tokens_details: Optional[CompletionTokensDetails] = None
    prompt_tokens: int
    prompt_tokens_details: Optional[PromptTokensDetails] = None
    total_tokens: int


class AzureChatMessage(BaseModel):
    annotations: Optional[List[Any]] = None
    content: Optional[str] = None
    refusal: Optional[str] = None
    role: Optional[str] = None


class AzureChatDelta(BaseModel):
    content: Optional[str] = None
    role: Optional[str] = None
    annotations: Optional[List[Any]] = None
    refusal: Optional[str] = None


class AzureChatChoice(BaseModel):
    content_filter_results: ContentFilterResults
    finish_reason: Optional[str] = None
    index: int
    logprobs: Optional[Any] = None
    # For regular responses
    message: Optional[AzureChatMessage] = None
    # For streaming responses
    delta: Optional[AzureChatDelta] = None


class ChatCompletionResponseAzure(BaseModel):
    choices: List[AzureChatChoice]
    created: int
    id: str
    model: str
    object: str
    system_fingerprint: Optional[str] = None
    prompt_filter_results: Optional[List[PromptFilterResults]] = None
    usage: Optional[AzureUsageInfo] = None
