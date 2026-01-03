from datetime import datetime, timedelta, timezone
import os

import allure
from e2e_backend.schemas.quotas_schemas import QuotaData


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Chat API")
@allure.suite("Чат с моделью")
class TestChatCompletionsTgpt:
    def setup_method(self):
        self.model = os.getenv("TGPT_MODEL")

    @allure.title("Чат с моделью провайдера Tgpt, stream=false")
    def test_chat_completion_tgpt(
        self, chat_completions_steps, chat_completions_verify
    ):
        messages = [
            {"role": "user", "content": "Your answer should contain 'autotest check'"}
        ]

        # Create a chat completion
        response = chat_completions_steps.chat_completion_tgpt(
            model=self.model, messages=messages, max_tokens=512, stream=False
        )

        # Verify the response structure
        chat_completions_verify.response_structure(response)

        # Verify the response contains the expected text
        chat_completions_verify.response_contains_text(response, "autotest")

    @allure.title("Чат с моделью провайдера Tgpt, stream=true")
    def test_chat_completion_tgpt_stream(
        self, chat_completions_steps, chat_completions_verify
    ):
        messages = [
            {"role": "user", "content": "Your answer should contain 'autotest check'"}
        ]

        # Create a chat completion
        response = chat_completions_steps.chat_completion_tgpt(
            model=self.model, messages=messages, max_tokens=512, stream=True
        )

        chat_completions_verify.streaming_response_chunks_content_compiled(
            response, "autotest check"
        )

    @allure.title("Чат с моделью провайдера Tgpt, stream=true, маскировка КИ")
    def test_chat_completion_tgpt_stream_mask_ci(
        self,
        chat_completions_steps,
        chat_completions_verify,
        proxy_records_steps,
        proxy_records_verify,
    ):
        messages = [
            {
                "role": "user",
                "content": "Привет, я - Федотов Александр Игоревич. Напиши мое ФИО",
            }
        ]

        # Create a chat completion
        chat_completions_steps.chat_completion_tgpt(
            model=self.model,
            messages=messages,
            max_tokens=512,
            stream=True,
            mask_critical_data="1",
            unmask_critical_data="0",
        )

        proxy_records = proxy_records_steps.get_proxy_records()
        proxy_records_steps.delete_proxy_records()
        proxy_records_verify.proxy_records_anon_headers(proxy_records, "1", "0")

    @allure.title("Чат с моделью провайдера Tgpt, демаскирование КИ")
    def test_chat_completion_tgpt_ci_unmask(
        self,
        chat_completions_steps,
        chat_completions_verify,
        proxy_records_steps,
        proxy_records_verify,
    ):
        messages = [
            {
                "role": "user",
                "content": "Привет, я - Федотов Александр Игоревич. Напиши мое ФИО",
            }
        ]

        # Create a chat completion with mask_critical_data=True
        response = chat_completions_steps.chat_completion_tgpt(
            model=self.model,
            messages=messages,
            max_tokens=512,
            stream=False,
            mask_critical_data="1",
            unmask_critical_data="0",
        )

        # Verify the response structure
        chat_completions_verify.response_structure(response)

        proxy_records = proxy_records_steps.get_proxy_records()
        proxy_records_steps.delete_proxy_records()
        proxy_records_verify.proxy_records_anon_headers(proxy_records, "1", "0")

    @allure.title("Чат с моделью провайдера Tgpt, stream=false")
    def test_chat_completion_tgpt_block_quota(
        self, chat_completions_steps, chat_completions_verify, quota_steps, quota_verify
    ):
        messages = [
            {"role": "user", "content": "Your answer should contain 'autotest check'"}
        ]

        # Create a chat completion
        future_time = datetime.now(timezone.utc) + timedelta(minutes=1000)
        block_data = {
            "block_reason": "test",
            "blocked_until": future_time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        quota = QuotaData(
            id=int(os.getenv("QUOTA_ID_DEV")), account_id=1, model_id=1, tpm=100
        )
        quota_steps.block_quota(quota, block_data)
        blocked_quota = quota_steps.get_quota(quota)
        quota_verify.quota_is_blocked(blocked_quota, block_data)

        chat_completions_steps.chat_completion_tgpt(
            model=self.model,
            messages=messages,
            max_tokens=512,
            stream=False,
            expected_status_code=400,
        )

        quota_steps.unblock_quota(quota)
        unblocked_quota = quota_steps.get_quota(quota)
        quota_verify.quota_is_not_blocked(unblocked_quota)
