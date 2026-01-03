import os

import allure


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Chat API")
@allure.suite("Чат с моделью")
class TestChatCompletionsOpenrouter:
    def setup_method(self):
        self.model = os.getenv("OPENROUTER_MODEL")

    @allure.title("Чат с моделью провайдера Openrouter, stream=False")
    def test_chat_completion_openrouter(
        self, chat_completions_steps, chat_completions_verify
    ):
        messages = [
            {"role": "user", "content": "Your answer should contain 'autotest check'"}
        ]

        # Create a chat completion
        response = chat_completions_steps.chat_completion_openrouter(
            model=self.model, messages=messages, max_tokens=512, stream=False
        )

        # Verify the response structure
        chat_completions_verify.response_structure(response)

        chat_completions_verify.response_contains_text(response, "autotest check")

    @allure.title("Чат с моделью провайдера Openrouter, stream=True")
    def test_chat_completion_openrouter_stream(
        self, chat_completions_steps, chat_completions_verify
    ):
        messages = [
            {"role": "user", "content": "Your answer should contain 'autotest check'"}
        ]

        response = chat_completions_steps.chat_completion_openrouter(
            model=self.model, messages=messages, max_tokens=512, stream=True
        )

        # Verify the response structure
        chat_completions_verify.streaming_response_chunks_content_compiled(
            response, "autotest check"
        )

    @allure.title("Чат с моделью провайдера Openrouter, stream=true, маскировка КИ")
    def test_chat_completion_openrouter_stream_mask_ci(
        self,
        chat_completions_steps,
        chat_completions_verify,
        proxy_records_steps,
        proxy_records_verify,
    ):
        messages = [
            {
                "role": "user",
                "content": "Hello i am Jhon Fedorov. Write my name",
            }
        ]

        # Create a chat completion
        response = chat_completions_steps.chat_completion_openrouter(
            model=self.model,
            messages=messages,
            max_tokens=512,
            stream=True,
            mask_critical_data="1",
            unmask_critical_data="0",
        )

        chat_completions_verify.streaming_response_chunks_content_compiled(
            response, "Jhon Fedorov"
        )
        proxy_records = proxy_records_steps.get_proxy_records()
        proxy_records_steps.delete_proxy_records()
        proxy_records_verify.proxy_records_anon_headers(proxy_records, "1", "0")

    @allure.title("Чат с моделью провайдера Openrouter, демаскирование КИ")
    def test_chat_completion_openrouter_ci_unmask(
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
        response = chat_completions_steps.chat_completion_openrouter(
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
        chat_completions_verify.response_contains_text(
            response, "Федотов Александр Игоревич"
        )

        proxy_records = proxy_records_steps.get_proxy_records()
        proxy_records_steps.delete_proxy_records()
        proxy_records_verify.proxy_records_anon_headers(proxy_records, "1", "0")

    @allure.title("Чат с моделью провайдера Openrouter, детекция КИ")
    def test_chat_completion_openrouter_ci_detection(
        self, chat_completions_steps, chat_completions_verify
    ):
        messages = [
            {
                "role": "user",
                "content": "Привет, я - Федотов Александр Игоревич. Напиши мое ФИО",
            }
        ]

        # Create a chat completion with mask_critical_data=True
        response_masked = chat_completions_steps.chat_completion_openrouter(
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
