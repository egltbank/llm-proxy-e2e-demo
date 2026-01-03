import os

import allure


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Chat API")
@allure.suite("Чат с моделью")
class TestChatCompletionsPerplexity:
    def setup_method(self):
        self.model = os.getenv("PERPLEXITY_MODEL")

    @allure.title("Чат с моделью провайдера Perplexety, stream=false")
    def test_chat_completion_perplexity(
        self, chat_completions_steps, chat_completions_verify
    ):
        # Define the model and message for the chat completion
        messages = [
            {"role": "user", "content": "Your answer should contain 'autotest check'"}
        ]

        # Create a chat completion
        response = chat_completions_steps.chat_completion_perplexity(
            model=self.model, messages=messages, max_tokens=512, stream=False
        )

        # Verify the response structure
        chat_completions_verify.response_structure(response)

        # Verify the response contains the expected text
        chat_completions_verify.response_contains_text(response, "autotest check")

    @allure.title("Чат с моделью провайдера Perplexety, stream=true")
    def test_chat_completion_perplexity_stream(
        self, chat_completions_steps, chat_completions_verify
    ):
        messages = [
            {"role": "user", "content": "Your answer should contain 'autotest check'"}
        ]

        # Create a chat completion
        response = chat_completions_steps.chat_completion_perplexity(
            model=self.model, messages=messages, max_tokens=512, stream=True
        )

        chat_completions_verify.streaming_response(response, "autotest check")

    @allure.title("Чат с моделью провайдера Perplexety, stream=true, маскировка КИ")
    def test_chat_completion_perplexity_stream_mask_ci(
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
        response = chat_completions_steps.chat_completion_perplexity(
            model=self.model,
            messages=messages,
            max_tokens=512,
            stream=True,
            mask_critical_data="1",
            unmask_critical_data="0",
        )

        chat_completions_verify.streaming_response(response, "Федотов")
        proxy_records = proxy_records_steps.get_proxy_records()
        proxy_records_steps.delete_proxy_records()
        proxy_records_verify.proxy_records_anon_headers(proxy_records, "1", "0")

    @allure.title("Чат с моделью провайдера Perplexity, демаскирование КИ")
    def test_chat_completion_perplexity_ci_unmask(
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
        response = chat_completions_steps.chat_completion_perplexity(
            model=self.model,
            messages=messages,
            max_tokens=512,
            stream=False,
            mask_critical_data="1",
            unmask_critical_data="0",
        )

        # Verify the response structure
        chat_completions_verify.response_structure(response)

        # Verify the response contains the expected text
        chat_completions_verify.response_contains_text(response, "Федотов")

        proxy_records = proxy_records_steps.get_proxy_records()
        proxy_records_steps.delete_proxy_records()
        proxy_records_verify.proxy_records_anon_headers(proxy_records, "1", "0")

    @allure.title("Чат с моделью провайдера Perplexity, детекция КИ")
    def test_chat_completion_perplexity_ci_detection(
        self, chat_completions_steps, chat_completions_verify
    ):
        messages = [
            {
                "role": "user",
                "content": "Привет, я - Федотов Александр Игоревич. Напиши мое ФИО",
            }
        ]

        # Create a chat completion with mask_critical_data=True
        response_masked = chat_completions_steps.chat_completion_perplexity(
            model=self.model,
            messages=messages,
            max_tokens=512,
            stream=False,
            expected_status_code=400,
            mask_critical_data="0",
            unmask_critical_data="0",
        )

        # Verify the response contains the expected text
        chat_completions_verify.response_contains_text(
            response_masked, "detected critical data"
        )
