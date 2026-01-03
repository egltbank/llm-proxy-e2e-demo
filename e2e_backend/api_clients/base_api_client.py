import requests
import os
import logging
import json
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from typing import Optional, Dict, Any, Union

# Configure basic logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)


class BaseAPIClient:
    # List of headers that contain sensitive information and should be masked in logs
    SENSITIVE_HEADERS = ["authorization", "x-api-key", "api-key", "token", "password"]

    def __init__(
        self,
        base_url: str,
        max_retries: int = 3,
        backoff_factor: float = 0.3,
        status_forcelist: tuple = (500, 502, 503, 504),
        timeout: Union[float, tuple] = (10, 60),
        logger: Optional[logging.Logger] = None,
    ):
        """
        Initialize the BaseAPIClient with retry and connection pooling capabilities.

        Args:
            base_url: Base URL for the API
            max_retries: Maximum number of retries for failed requests
            backoff_factor: Backoff factor for retries (sleep = backoff_factor * (2 ** (retry_number - 1)))
            status_forcelist: HTTP status codes that should trigger a retry
            timeout: Request timeout as (connect_timeout, read_timeout) or a single value for both
            logger: Custom logger instance. If None, a default logger will be created.
        """
        self.headers: Dict[str, str] = {}
        self.base_url = base_url
        self.timeout = timeout
        self.headers["Authorization"] = (
            f"Basic {os.getenv('LLM_PROXY_ADMIN_API_TOKEN')}"
        )

        # Set up logger
        self.logger = logger or logging.getLogger(__name__)

        # Setup session with retry logic and connection pooling
        self.session = requests.Session()
        retry_strategy = Retry(
            total=max_retries,
            backoff_factor=backoff_factor,
            status_forcelist=status_forcelist,
            allowed_methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
        )
        adapter = HTTPAdapter(
            max_retries=retry_strategy, pool_connections=10, pool_maxsize=10
        )
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

    def _mask_sensitive_headers(self, headers: Dict[str, str]) -> Dict[str, str]:
        """
        Create a copy of headers with sensitive information masked.

        Args:
            headers: Original headers dictionary

        Returns:
            Dictionary with sensitive headers masked
        """
        masked_headers = {}
        for key, value in headers.items():
            if key.lower() in self.SENSITIVE_HEADERS:
                masked_headers[key] = "********"
            else:
                masked_headers[key] = value
        return masked_headers

    def _format_request_data(self, data: Any) -> str:
        """
        Format request data for logging.

        Args:
            data: Request data (can be dict, string, bytes, etc.)

        Returns:
            Formatted string representation of data
        """
        if data is None:
            return "None"

        if isinstance(data, (dict, list)):
            try:
                return json.dumps(data, indent=2, ensure_ascii=False)
            except (TypeError, ValueError):
                return str(data)
        elif isinstance(data, bytes):
            try:
                return data.decode("utf-8")
            except UnicodeDecodeError:
                return f"<binary data: {len(data)} bytes>"
        else:
            return str(data)

    def _send_request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        """
        Send an HTTP request with retry logic.

        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint to call
            **kwargs: Additional arguments to pass to the request

        Returns:
            Response object from the request
        """
        url = f"{self.base_url}{endpoint}"

        # Set default timeout if not provided in kwargs
        if "timeout" not in kwargs:
            kwargs["timeout"] = self.timeout

        # Log request details at DEBUG level
        self.logger.debug(f"Sending {method} request to {url}")

        # Log request headers (with sensitive information masked)
        masked_headers = self._mask_sensitive_headers(self.headers)
        self.logger.debug(f"Request headers: {masked_headers}")

        # Log request data/body if present
        if "json" in kwargs:
            self.logger.debug(
                f"Request JSON data: {self._format_request_data(kwargs['json'])}"
            )
        elif "data" in kwargs:
            self.logger.debug(
                f"Request form data: {self._format_request_data(kwargs['data'])}"
            )

        # Log request params if present
        if "params" in kwargs:
            self.logger.debug(
                f"Request params: {self._format_request_data(kwargs['params'])}"
            )

        try:
            # If json data is provided, manually serialize it with ensure_ascii=False
            if "json" in kwargs:
                json_data = kwargs.pop("json")
                kwargs["data"] = json.dumps(json_data, ensure_ascii=False).encode(
                    "utf-8"
                )

                # Prepare headers
                request_headers = self.headers.copy()
                if "headers" in kwargs:
                    request_headers.update(kwargs.pop("headers"))
                request_headers["Content-Type"] = "application/json"
            else:
                request_headers = self.headers

            response = self.session.request(
                method=method, url=url, headers=request_headers, **kwargs
            )

            # Log basic response info
            self.logger.debug(
                f"Received response from {url}: status_code={response.status_code}"
            )

            return response
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Request failed: {e}")
            raise

    def assert_status_code(
        self, response: requests.Response, expected_status: int = None
    ) -> None:
        """
        Assert that the response status code matches the expected status code.

        Args:
            response: Response object from the request
            expected_status: Expected HTTP status code

        Raises:
            AssertionError: If the response status code does not match the expected status code
        """
        if response.status_code != expected_status:
            # Log detailed information about the unexpected status code
            self.logger.error(
                f"Unexpected status code: {response.status_code}. Expected: {expected_status}."
            )

            # Log request details
            self.logger.error(f"Request URL: {response.request.url}")
            self.logger.error(f"Request method: {response.request.method}")

            # Log request headers (with sensitive information masked)
            if hasattr(response.request, "headers"):
                masked_headers = self._mask_sensitive_headers(
                    dict(response.request.headers)
                )
                self.logger.error(f"Request headers: {masked_headers}")

            # Log request body if available
            if hasattr(response.request, "body") and response.request.body:
                self.logger.error(
                    f"Request body: {self._format_request_data(response.request.body)}"
                )

            # Log response headers
            self.logger.error(f"Response headers: {dict(response.headers)}")

            # Log response body
            try:
                response_body = response.json()
                self.logger.error(
                    f"Response body: {json.dumps(response_body, indent=2, ensure_ascii=False)}"
                )
            except ValueError:
                self.logger.error(f"Response body: {response.text}")

            # Raise assertion error
            error_msg = (
                f"Unexpected status code: {response.status_code}. "
                f"Expected: {expected_status}. Response: {response.text}"
            )
            raise AssertionError(error_msg)

    def parse_response(self, response: requests.Response) -> Optional[Dict[str, Any]]:
        """
        Parse the JSON response from the API.

        Args:
            response: Response object from the request

        Returns:
            Parsed JSON response as a dictionary or None if parsing fails

        Raises:
            ValueError: If the response is not valid JSON and cannot be parsed
        """
        try:
            return response.json()
        except ValueError as e:
            # Log detailed information about the parsing failure
            self.logger.error(f"Failed to parse JSON response from {response.url}")
            self.logger.error(f"Response status code: {response.status_code}")
            self.logger.error(f"Response headers: {dict(response.headers)}")

            # Log the first 1000 characters of the response to avoid flooding logs
            response_preview = response.text[:1000]
            if len(response.text) > 1000:
                response_preview += "... [truncated]"
            self.logger.error(f"Response content: {response_preview}")

            # Log content type for additional context
            content_type = response.headers.get("Content-Type", "unknown")
            self.logger.error(f"Content-Type: {content_type}")

            error_msg = f"Response is not valid JSON: {response_preview}"
            raise ValueError(error_msg) from e

    def parse_streaming_response(self, response: requests.Response) -> list[dict]:
        items = []
        try:
            for line in response.iter_lines(decode_unicode=True):
                if not line.strip():
                    continue

                # Skip SSE comments
                if line.startswith(": "):
                    continue

                # Skip OpenRouter/system markers
                if "OPENROUTER" in line.upper():
                    continue

                # Skip Anthropic/other SSE event markers
                if line.startswith("event:"):
                    continue

                # Extract JSON payload from "data: ..." lines
                if line.startswith("data: "):
                    line = line[len("data: ") :]

                # End of stream
                if line.strip() == "[DONE]":
                    break

                try:
                    chunk = json.loads(line)

                    # --- Skip non-content types (but keep `content_block_delta`) ---
                    if chunk.get("type") in {
                        "message_stop",
                        "message_delta",
                        "content_block_stop",
                        "content_block_start",
                        "ping",
                    }:
                        continue

                    # --- Anthropic-style delta text ---
                    if chunk.get("type") == "content_block_delta":
                        delta = chunk.get("delta", {})
                        text = delta.get("text")
                        if text and text.strip():
                            items.append(
                                {
                                    "type": chunk.get("type"),
                                    "index": chunk.get("index"),
                                    "delta": delta,
                                    # wrap in list of TextContent objects
                                    "content": [{"type": "text", "text": text}],
                                }
                            )
                        continue

                    # --- OpenAI-style choices ---
                    if chunk.get("choices"):
                        has_content = False
                        for choice in chunk.get("choices", []):
                            delta = choice.get("delta", {})
                            message = choice.get("message", {})

                            delta_content = delta.get("content") if delta else None
                            message_content = (
                                message.get("content") if message else None
                            )

                            if (delta_content and delta_content.strip()) or (
                                message_content and message_content.strip()
                            ):
                                has_content = True
                                break

                        if has_content:
                            items.append(chunk)

                except json.JSONDecodeError as e:
                    self.logger.error(f"Failed to decode JSON line: {line}, {e}")
                    raise

            return items

        except Exception as e:
            self.logger.error(f"Error while parsing streaming response: {e}")
            self.logger.error(f"Preview: {response.text[:1000]}")
            raise
