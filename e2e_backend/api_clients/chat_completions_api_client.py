import requests
import os
from e2e_backend.api_clients.base_api_client import BaseAPIClient


class ChatCompletionsApiClient(BaseAPIClient):
    def __init__(self, base_url: str):
        super().__init__(base_url)
        self.headers["Authorization"] = f"Bearer {os.getenv('LLM_PROXY_CHAT_TOKEN')}"

    def chat_completion_v1(
        self,
        model: str,
        messages: list,
        max_tokens: int = 512,
        stream: bool = False,
        mask_critical_data: str = None,
        unmask_critical_data: str = None,
    ) -> requests.Response:
        data = {
            "model": model,
            "messages": messages,
            "max_tokens": max_tokens,
            "stream": stream,
        }

        # Store original headers
        original_headers = self.headers.copy()

        try:
            # Add the mask/unmask headers if specified
            if mask_critical_data is not None:
                self.headers["X-Proxy-Mask-Critical-Data"] = mask_critical_data
            if unmask_critical_data is not None:
                self.headers["X-Proxy-Unmask-Critical-Data"] = unmask_critical_data

            return self._send_request("POST", "/v1/chat/completions", json=data)
        finally:
            # Restore original headers
            self.headers = original_headers

    def chat_completion(
        self,
        model: str,
        messages: list,
        max_tokens: int = 512,
        stream: bool = False,
        mask_critical_data: str = None,
        unmask_critical_data: str = None,
    ) -> requests.Response:
        data = {
            "model": model,
            "messages": messages,
            "max_tokens": max_tokens,
            "stream": stream,
        }

        # Store original headers
        original_headers = self.headers.copy()

        try:
            # Add the mask/unmask headers if specified
            if mask_critical_data is not None:
                self.headers["X-Proxy-Mask-Critical-Data"] = mask_critical_data
            if unmask_critical_data is not None:
                self.headers["X-Proxy-Unmask-Critical-Data"] = unmask_critical_data

            return self._send_request("POST", "/chat/completions", json=data)
        finally:
            # Restore original headers
            self.headers = original_headers

    def chat_completion_v1_messages(
        self,
        model: str,
        messages: list,
        max_tokens: int = 512,
        stream: bool = False,
        mask_critical_data: str = None,
        unmask_critical_data: str = None,
    ) -> requests.Response:
        data = {
            "model": model,
            "messages": messages,
            "max_tokens": max_tokens,
            "stream": stream,
        }

        # Store original headers
        original_headers = self.headers.copy()

        self.headers["anthropic-version"] = "2023-06-01"

        try:
            # Add the mask/unmask headers if specified
            if mask_critical_data is not None:
                self.headers["X-Proxy-Mask-Critical-Data"] = mask_critical_data
            if unmask_critical_data is not None:
                self.headers["X-Proxy-Unmask-Critical-Data"] = unmask_critical_data

            return self._send_request("POST", "/v1/messages", json=data)
        finally:
            # Restore original headers
            self.headers = original_headers

    def create_response_v1(self, model: str, input: str) -> requests.Response:
        """Call /v1/responses with a simple input payload.

        This mirrors OpenAI's Responses API used by some providers.
        """
        data = {"model": model, "input": input}
        return self._send_request("POST", "/v1/responses", json=data)
