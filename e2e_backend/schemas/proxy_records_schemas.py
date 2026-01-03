from pydantic import BaseModel, Field
from typing import Optional, List, Any


class ResponseHeaders(BaseModel):
    Access_Control_Allow_Origin: Optional[str] = None
    Cf_Ray: Optional[str] = None
    Connection: Optional[str] = None
    Content_Type: Optional[str] = None
    Date: Optional[str] = None
    Permissions_Policy: Optional[str] = None
    Referrer_Policy: Optional[str] = None
    Server: Optional[str] = None
    Vary: Optional[str] = None
    X_Content_Type_Options: Optional[str] = None


class ChoiceMessage(BaseModel):
    role: str
    content: str
    refusal: Optional[Any] = None
    reasoning: Optional[Any] = None


class Choice(BaseModel):
    logprobs: Optional[Any] = None
    finish_reason: str
    native_finish_reason: str
    index: int
    message: ChoiceMessage


class PromptTokensDetails(BaseModel):
    cached_tokens: int
    audio_tokens: int


class CompletionTokensDetails(BaseModel):
    reasoning_tokens: int


class Usage(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    prompt_tokens_details: PromptTokensDetails
    completion_tokens_details: CompletionTokensDetails


class ResponseBodyDecoded(BaseModel):
    id: str
    provider: str
    model: str
    object: str
    created: int
    choices: List[Choice]
    system_fingerprint: str
    usage: Usage


class ResponseData(BaseModel):
    status_code: int
    headers: ResponseHeaders
    body: List[str]


class RequestHeaders(BaseModel):
    Accept: Optional[str] = Field(None, alias="Accept")
    Accept_Encoding: Optional[str] = Field(None, alias="Accept-Encoding")
    Authorization: Optional[str] = Field(None, alias="Authorization")
    Cache_Control: Optional[str] = Field(None, alias="Cache-Control")
    Content_Length: Optional[str] = Field(None, alias="Content-Length")
    Content_Type: Optional[str] = Field(None, alias="Content-Type")
    Postman_Token: Optional[str] = Field(None, alias="Postman-Token")
    User_Agent: Optional[str] = Field(None, alias="User-Agent")
    X_Envoy_Attempt_Count: Optional[str] = Field(None, alias="X-Envoy-Attempt-Count")
    X_Envoy_Expected_Rq_Timeout_Ms: Optional[str] = Field(
        None, alias="X-Envoy-Expected-Rq-Timeout-Ms"
    )
    X_Envoy_Internal: Optional[str] = Field(None, alias="X-Envoy-Internal")
    X_Forwarded_For: Optional[str] = Field(None, alias="X-Forwarded-For")
    X_Forwarded_Proto: Optional[str] = Field(None, alias="X-Forwarded-Proto")
    X_K8s_Istio_Drop_Ok: Optional[str] = Field(None, alias="X-K8s-Istio-Drop-Ok")
    X_K8s_Istio_Sage_Group: Optional[str] = Field(None, alias="X-K8s-Istio-Sage-Group")
    X_Proxy_Mask_Critical_Data: Optional[str] = Field(
        None, alias="X-Proxy-Mask-Critical-Data"
    )
    X_Proxy_Unmask_Critical_Data: Optional[str] = Field(
        None, alias="X-Proxy-Unmask-Critical-Data"
    )
    X_Request_Id: Optional[str] = Field(None, alias="X-Request-Id")


class RequestData(BaseModel):
    url: str
    headers: RequestHeaders
    body: str  # закодированный base64 payload


# -------------------- ROOT --------------------


class ProxyRecordData(BaseModel):
    request: RequestData
    response: ResponseData
