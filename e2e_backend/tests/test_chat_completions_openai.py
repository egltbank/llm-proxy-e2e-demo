import os

import allure


@allure.epic("LLM Platform")
@allure.feature("LLM Proxy")
@allure.story("Chat API")
@allure.suite("Чат с моделью")
class TestChatCompletionsOpenai:
    def setup_method(self):
        self.model = os.getenv("OPENAI_MODEL")

    @allure.title("Чат с моделью провайдера OpenAI, stream=false")
    def test_chat_completion_openai(
        self, chat_completions_steps, chat_completions_verify
    ):
        # Define the model and message for the chat completion
        messages = [
            {"role": "user", "content": "Your answer should contain 'autotest check'"}
        ]

        # Create a chat completion
        response = chat_completions_steps.chat_completion_openai(
            model=self.model, messages=messages, max_tokens=512, stream=False
        )

        # Verify the response structure
        chat_completions_verify.response_structure(response)

        # Verify the response contains the expected text
        chat_completions_verify.response_contains_text(response, "autotest check")

    @allure.title("Чат с моделью провайдера OpenAI, stream=true")
    def test_chat_completion_openai_stream(
        self, chat_completions_steps, chat_completions_verify
    ):
        messages = [
            {"role": "user", "content": "Your answer should contain 'autotest check'"}
        ]

        response = chat_completions_steps.chat_completion_openai(
            model=self.model, messages=messages, max_tokens=512, stream=True
        )

        # Verify the response structure
        chat_completions_verify.streaming_response_chunks_content_compiled(
            response, "autotest check"
        )

    @allure.title("Чат с моделью провайдера OpenAI, демаскирование КИ")
    def test_chat_completion_openai_ci_unmask(
        self, chat_completions_steps, chat_completions_verify
    ):
        # Define the model and message for the chat completion
        messages = [
            {
                "role": "user",
                "content": "Привет, я - Федотов Александр Игоревич. Напиши мое ФИО",
            }
        ]

        # Create a chat completion with mask_critical_data=True
        response = chat_completions_steps.chat_completion_openai(
            model=self.model,
            messages=messages,
            max_tokens=512,
            stream=False,
            mask_critical_data="1",
        )

        # Verify the response structure
        chat_completions_verify.response_structure(response)

        # Verify the response contains the expected text
        chat_completions_verify.response_contains_text(
            response, "Федотов Александр Игоревич"
        )

    @allure.title("Чат с моделью провайдера OpenAI, детекция КИ")
    def test_chat_completion_openai_ci_detection(
        self, chat_completions_steps, chat_completions_verify
    ):
        # Define the model and message for the chat completion
        messages = [
            {
                "role": "user",
                "content": "Привет, я - Федотов Александр Игоревич. Напиши мое ФИО",
            }
        ]

        # Create a chat completion with mask_critical_data=True
        response_masked = chat_completions_steps.chat_completion_openai(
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

    @allure.title("Responses API /v1/responses OpenAI - text output contains autotest")
    def test_chat_completion_openai_responses_api(
        self, chat_completions_steps, chat_completions_verify
    ):
        # Use prompt that instructs model to include autotest check token
        # so verification is consistent with other tests
        input_text = "Привет. Your answer should contain 'autotest check'"

        response = chat_completions_steps.chat_response_openai(
            model=self.model, _input=input_text
        )

        # Verify textual output contains the expected autotest marker
        chat_completions_verify.response_contains_text_responses(
            response, "autotest check"
        )
