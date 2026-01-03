import allure
from typing import Union, List
from pydantic import BaseModel

from e2e_backend.schemas.chat_completions_schemas import ErrorResponse
from e2e_backend.verify.verify_helpers import VerifyHelpers


class ChatCompletionsVerify:
    @allure.step("Verify chat completion response contains text {expected_text}")
    def response_contains_text(
        self, response: Union[BaseModel, ErrorResponse], expected_text: str
    ):
        if isinstance(response, ErrorResponse):
            if expected_text.lower() not in response.error.lower():
                raise AssertionError(
                    f"Expected text '{expected_text}' not found in error message"
                )
        else:
            VerifyHelpers.verify_list_not_empty(response.choices, "Response choices")
            content = response.choices[0].message.content
            if expected_text.lower() not in content.lower():
                raise AssertionError(
                    f"Expected text '{expected_text}' not found in response content"
                )

    @allure.step("Verify chat completion response structure")
    def response_structure(self, response: BaseModel):
        if not response.id:
            raise AssertionError("Response ID is missing")
        VerifyHelpers.verify_field_starts_with(
            response.object, "chat.completion", "Object type"
        )
        VerifyHelpers.verify_list_not_empty(response.choices, "Response choices")
        if not response.choices[0].message.content:
            raise AssertionError("Message content is missing")
        if response.usage.prompt_tokens <= 0:
            raise AssertionError("Prompt tokens count is missing or zero")
        if response.usage.completion_tokens <= 0:
            raise AssertionError("Completion tokens count is missing or zero")
        if response.usage.total_tokens <= 0:
            raise AssertionError("Total tokens count is missing or zero")

    @allure.step("Verify streaming response with structure and content checks")
    def streaming_response(self, response: List[BaseModel], expected_text: str):
        if len(response) <= 1:
            raise AssertionError("Streaming response should contain more than 1 item")

        last_error = None
        for item in response:
            try:
                self.response_structure(item)
                self.response_contains_text(item, expected_text)
                return
            except AssertionError as e:
                last_error = e
                continue

        if last_error:
            raise last_error

    @allure.step("Verify streaming response with structure and compiled chunks content")
    def streaming_response_chunks_content_compiled(
        self, response: List[BaseModel], expected_text: str
    ):
        if len(response) <= 1:
            raise AssertionError("Streaming response should contain more than 1 chunk")

        compiled_content = ""

        for item in response:
            if hasattr(item, "choices") and item.choices:
                choice = item.choices[0]
                if (
                    hasattr(choice, "delta")
                    and choice.delta
                    and hasattr(choice.delta, "content")
                ):
                    if choice.delta.content:
                        compiled_content += choice.delta.content

        if not compiled_content:
            raise AssertionError("Compiled content from streaming chunks is empty")

        if expected_text.lower() not in compiled_content.lower():
            snippet = compiled_content[:200]
            raise AssertionError(
                f"Expected text '{expected_text}' not found in compiled content (snippet='{snippet}...')"
            )

    @allure.step("Verify Anthropic response contains text")
    def response_contains_text_anthropic(
        self, response: Union[BaseModel, ErrorResponse], expected_text: str
    ):
        if isinstance(response, ErrorResponse):
            if expected_text.lower() not in response.error.lower():
                raise AssertionError(
                    f"Expected text '{expected_text}' not found in error message"
                )
        else:
            VerifyHelpers.verify_list_not_empty(response.content, "Response content")
            texts = [
                block.text
                for block in response.content
                if getattr(block, "type", None) == "text" and hasattr(block, "text")
            ]
            if not texts:
                raise AssertionError(
                    "No text blocks found in Anthropic response content"
                )

            full_text = " ".join(texts)

            if expected_text.lower() not in full_text.lower():
                raise AssertionError(
                    f"Expected text '{expected_text}' not found in response content"
                )

    @allure.step("Verify Responses API response contains text {expected_text}")
    def response_contains_text_responses(self, response: dict, expected_text: str):
        # Response is expected to be a dict parsed from /v1/responses
        if not response:
            raise AssertionError("Empty response")

        output = response.get("output") or response.get("output")
        if not output or not isinstance(output, list):
            raise AssertionError("No output array found in response")

        # Drill down to first message content text
        first = output[0]
        content = first.get("content") if isinstance(first, dict) else None
        if not content or not isinstance(content, list):
            raise AssertionError("No content found in first output item")

        # Look for a block with type output_text and take its text
        texts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "output_text":
                text = block.get("text")
                if text:
                    texts.append(text)

        if not texts:
            # Try fallback: some providers nest text differently
            # Search for any 'text' fields in nested content
            def collect_texts(obj):
                found = []
                if isinstance(obj, dict):
                    for k, v in obj.items():
                        if k == "text" and isinstance(v, str):
                            found.append(v)
                        else:
                            found.extend(collect_texts(v))
                elif isinstance(obj, list):
                    for item in obj:
                        found.extend(collect_texts(item))
                return found

            texts = collect_texts(response.get("output", []))

        if not texts:
            raise AssertionError("No textual content found in Responses API output")

        full_text = " ".join(texts)
        if expected_text.lower() not in full_text.lower():
            snippet = full_text[:200]
            raise AssertionError(
                f"Expected text '{expected_text}' not found in response output (snippet='{snippet}...')"
            )

    @allure.step("Verify Anthropic response structure")
    def response_structure_anthropic(self, response: BaseModel):
        if not response.id:
            raise AssertionError("Response ID is missing")
        if response.type != "message":
            raise AssertionError(f"Unexpected response type: {response.type}")
        if response.role not in ["assistant", "user"]:
            raise AssertionError("Invalid role in response")
        if not response.model:
            raise AssertionError("Model field is missing")
        VerifyHelpers.verify_list_not_empty(response.content, "Response content")
        if not any(
            getattr(block, "type", None) == "text" and getattr(block, "text", None)
            for block in response.content
        ):
            raise AssertionError("No valid text block found in content")
        if response.usage.input_tokens <= 0:
            raise AssertionError("Input tokens missing or zero")
        if response.usage.output_tokens <= 0:
            raise AssertionError("Output tokens missing or zero")
        if response.usage.service_tier not in ["standard", "premium"]:
            raise AssertionError(
                f"Unexpected service_tier: {response.usage.service_tier}"
            )

    @allure.step("Verify compiled chunks for Anthropic streaming response")
    def streaming_response_chunks_content_compiled_anthropic(
        self, response: List[BaseModel], expected_text: str
    ):
        if len(response) <= 1:
            raise AssertionError("Streaming response should contain more than 1 chunk")

        compiled_content = ""

        for chunk in response:
            if getattr(chunk, "delta", None) and getattr(chunk.delta, "text", None):
                compiled_content += chunk.delta.text
            elif (
                getattr(chunk, "content_block", None)
                and chunk.content_block.get("type") == "text"
            ):
                compiled_content += chunk.content_block.get("text", "")

        if not compiled_content:
            raise AssertionError("Compiled content from streaming chunks is empty")

        if expected_text.lower() not in compiled_content.lower():
            snippet = compiled_content[:200]
            raise AssertionError(
                f"Expected text '{expected_text}' not found in compiled Anthropic content (snippet='{snippet}...')"
            )
