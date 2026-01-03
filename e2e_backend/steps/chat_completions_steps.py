import allure
from typing import Union, Type

from e2e_backend.schemas.chat_completion_schemas_anthropic import (
    ChatCompletionResponseAnthropic,
)
from e2e_backend.schemas.chat_completion_schemas_openai import (
    ChatCompletionResponseOpenAI,
)
from e2e_backend.schemas.chat_completion_schemas_openrouter import (
    ChatCompletionResponseOpenrouter,
)
from e2e_backend.schemas.chat_completion_shemas_perplexity import (
    ChatCompletionResponsePerplexity,
)
from e2e_backend.schemas.chat_completions_schema_azure import (
    ChatCompletionResponseAzure,
)
from e2e_backend.schemas.chat_completions_schemas import (
    ErrorResponse,
)
from e2e_backend.schemas.chat_completions_schemas_tgpt import ChatCompletionResponseTgpt


class ChatCompletionsSteps:
    def __init__(self, chat_completions_api_client):
        self.client = chat_completions_api_client

    def _chat_completion_generic(
        self,
        response_class: Type,
        api_type: int = 0,
        model: str = None,
        messages: list = None,
        max_tokens: int = 512,
        stream: bool = False,
        expected_status_code: int = 200,
        mask_critical_data: str = None,
        unmask_critical_data: str = None,
    ) -> Union[list, ErrorResponse, object]:
        """Generic chat completion handler"""

        if api_type == 0:
            api_method = self.client.chat_completion
        elif api_type == 1:
            api_method = self.client.chat_completion_v1
        else:
            api_method = self.client.chat_completion_v1_messages

        response = api_method(
            model=model,
            messages=messages,
            max_tokens=max_tokens,
            stream=stream,
            mask_critical_data=mask_critical_data,
            unmask_critical_data=unmask_critical_data,
        )

        self.client.assert_status_code(response, expected_status_code)

        if stream:
            return [
                response_class(**c)
                for c in self.client.parse_streaming_response(response)
            ]

        parsed_response = self.client.parse_response(response)

        if expected_status_code == 400:
            return ErrorResponse(**parsed_response)

        return response_class(**parsed_response)

    @allure.step("Create chat completion Perplexity")
    def chat_completion_perplexity(self, *args, **kwargs) -> Union[
        ChatCompletionResponsePerplexity,
        ErrorResponse,
        list[ChatCompletionResponsePerplexity],
    ]:
        return self._chat_completion_generic(
            ChatCompletionResponsePerplexity, *args, **kwargs
        )

    @allure.step("Create chat completion Tgpt")
    def chat_completion_tgpt(
        self, *args, **kwargs
    ) -> Union[
        ChatCompletionResponseTgpt, ErrorResponse, list[ChatCompletionResponseTgpt]
    ]:
        return self._chat_completion_generic(
            ChatCompletionResponseTgpt, *args, **kwargs
        )

    @allure.step("Create chat completion Azure")
    def chat_completion_azure(
        self, *args, **kwargs
    ) -> Union[
        ChatCompletionResponseAzure, ErrorResponse, list[ChatCompletionResponseAzure]
    ]:
        return self._chat_completion_generic(
            ChatCompletionResponseAzure, *args, **kwargs
        )

    @allure.step("Create chat completion OpenAI")
    def chat_completion_openai(
        self, *args, **kwargs
    ) -> Union[
        ChatCompletionResponseOpenAI, ErrorResponse, list[ChatCompletionResponseOpenAI]
    ]:
        return self._chat_completion_generic(
            ChatCompletionResponseOpenAI, api_type=1, *args, **kwargs
        )

    @allure.step("Create response (Responses API) OpenAI")
    def chat_response_openai(
        self, model: str, _input: str, expected_status_code: int = 200
    ) -> dict:
        response = self.client.create_response_v1(model=model, input=_input)
        self.client.assert_status_code(response, expected_status_code)
        return self.client.parse_response(response)

    @allure.step("Create chat completion Anthropic")
    def chat_completion_anthropic(self, *args, **kwargs) -> Union[
        ChatCompletionResponseAnthropic,
        ErrorResponse,
        list[ChatCompletionResponseAnthropic],
    ]:
        return self._chat_completion_generic(
            ChatCompletionResponseAnthropic, api_type=2, *args, **kwargs
        )

    @allure.step("Create chat completion Openrouter")
    def chat_completion_openrouter(self, *args, **kwargs) -> Union[
        ChatCompletionResponseOpenrouter,
        ErrorResponse,
        list[ChatCompletionResponseOpenrouter],
    ]:
        return self._chat_completion_generic(
            ChatCompletionResponseOpenrouter, api_type=1, *args, **kwargs
        )
