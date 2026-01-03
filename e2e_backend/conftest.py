import os
from datetime import datetime

import pytest

from e2e_backend.api_clients.models_api_client import ModelsApiClient
from e2e_backend.api_clients.pools_api_client import PoolsApiClient
from e2e_backend.api_clients.accounts_api_client import AccountsApiClient
from e2e_backend.api_clients.providers_api_client import ProvidersApiClient
from e2e_backend.api_clients.proxy_records_api_client import ProxyRecordsApiClient
from e2e_backend.api_clients.quotas_api_client import QuotasApiClient
from e2e_backend.api_clients.access_rules_api_client import AccessRulesApiClient
from e2e_backend.api_clients.provider_api_keys_api_client import (
    ProviderApiKeysApiClient,
)
from e2e_backend.api_clients.account_api_keys_api_client import (
    AccountApiKeysApiClient,
)
from e2e_backend.api_clients.chat_completions_api_client import (
    ChatCompletionsApiClient,
)
from e2e_backend.schemas.providers_schemas import ProviderData
from e2e_backend.schemas.quotas_schemas import QuotaData
from e2e_backend.schemas.access_rules_schemas import AccessRuleType, AccessRuleData
from e2e_backend.schemas.provider_api_keys_schemas import ProviderApiKeyData
from e2e_backend.steps.model_steps import ModelSteps
from e2e_backend.steps.pool_steps import PoolSteps
from e2e_backend.steps.account_steps import AccountSteps
from e2e_backend.steps.provider_steps import ProviderSteps
from e2e_backend.steps.proxy_records_steps import ProxyRecordsSteps
from e2e_backend.steps.quota_steps import QuotaSteps
from e2e_backend.steps.access_rule_steps import AccessRuleSteps
from e2e_backend.steps.provider_api_key_steps import ProviderApiKeySteps
from e2e_backend.steps.account_api_key_steps import AccountApiKeySteps
from e2e_backend.steps.chat_completions_steps import ChatCompletionsSteps
from e2e_backend.verify.model_verify import ModelVerify
from e2e_backend.verify.pool_verify import PoolVerify
from e2e_backend.verify.account_verify import AccountVerify
from e2e_backend.verify.provider_verify import ProviderVerify
from e2e_backend.verify.proxy_records_verify import ProxyRecordsVerify
from e2e_backend.verify.quota_verify import QuotaVerify
from e2e_backend.verify.access_rule_verify import AccessRuleVerify
from e2e_backend.verify.provider_api_key_verify import ProviderApiKeyVerify
from e2e_backend.verify.account_api_key_verify import AccountApiKeyVerify
from e2e_backend.verify.chat_completions_verify import ChatCompletionsVerify
from e2e_backend.helpers.thermostat_helper import ThermostatFlagFetcher
from functools import lru_cache


def get_timestamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S_%f")


@lru_cache(maxsize=None)
def get_flag(flag_name: str, default: bool = True) -> bool:
    fetcher = ThermostatFlagFetcher()
    if fetcher.initialize():
        return fetcher.get_flag_value(flag_name, default)
    return default


def skip_if_disabled(request, class_name: str, flag_name: str, provider: str):
    if request.cls and request.cls.__name__ == class_name:
        if not get_flag(flag_name):
            pytest.skip(f"{provider} tests disabled via feature flag")


@pytest.fixture(autouse=True)
def skip_openai_tests(request):
    skip_if_disabled(
        request, "TestChatCompletionsOpenai", "enable_openai_tests", "OpenAI"
    )


@pytest.fixture(autouse=True)
def skip_azure_tests(request):
    skip_if_disabled(request, "TestChatCompletionsAzure", "enable_azure_tests", "Azure")


@pytest.fixture(autouse=True)
def skip_tgpt_tests(request):
    skip_if_disabled(request, "TestChatCompletionsTgpt", "enable_tgpt_tests", "Tgpt")


@pytest.fixture(autouse=True)
def skip_perplexity_tests(request):
    skip_if_disabled(
        request,
        "TestChatCompletionsPerplexity",
        "enable_perplexity_tests",
        "Perplexity",
    )


@pytest.fixture(autouse=True)
def skip_openrouter_tests(request):
    skip_if_disabled(
        request,
        "TestChatCompletionsOpenrouter",
        "enable_openrouter_tests",
        "Openrouter",
    )


@pytest.fixture
def models_api_client():
    return ModelsApiClient(base_url=os.getenv("ADMIN_BASE_URL"))


@pytest.fixture
def model_verify():
    return ModelVerify()


@pytest.fixture
def model_steps(models_api_client):
    return ModelSteps(models_api_client)


@pytest.fixture
def crud_model(models_api_client, model_steps, request, model_verify):
    timestamp = get_timestamp()
    model_request = {
        "name": f"CRUD Model {timestamp}",
        "description": "CRUD workflow autotest model",
        "tenant": "autotests",
        "criticality_level": "ZERO",
        "default_tpm": 10,
        "max_tpm": 20,
        "context_length": 100,
        "provider_id": 1,
        "type": "COMPLETIONS",
    }
    created_model = model_steps.get_model(model_steps.create_model(model_request))
    model_verify.model_data(
        created_model, created_model.model_copy(update=model_request)
    )

    yield created_model

    try:
        model_steps.delete_model(created_model)
    except Exception as e:
        if "400" not in str(e):
            raise


@pytest.fixture
def proxy_records_api_client():
    return ProxyRecordsApiClient(base_url=os.getenv("ADMIN_BASE_URL"))


@pytest.fixture
def proxy_records_steps(proxy_records_api_client):
    return ProxyRecordsSteps(proxy_records_api_client)


@pytest.fixture
def proxy_records_verify():
    return ProxyRecordsVerify()


@pytest.fixture
def pools_api_client():
    return PoolsApiClient(base_url=os.getenv("ADMIN_BASE_URL"))


@pytest.fixture
def pool_verify():
    return PoolVerify()


@pytest.fixture
def pool_steps(pools_api_client):
    return PoolSteps(pools_api_client)


@pytest.fixture
def crud_pool(pool_steps, request, pool_verify):
    timestamp = get_timestamp()
    pool_request_data = {"name": f"CRUD Pool {timestamp}"}
    created_pool = pool_steps.get_pool(pool_steps.create_pool(pool_request_data))
    pool_verify.pool_data(
        created_pool, created_pool.model_copy(update=pool_request_data)
    )

    yield created_pool

    try:
        pool_steps.delete_pool(created_pool)
    except Exception as e:
        if "400" not in str(e):
            raise


@pytest.fixture
def accounts_api_client():
    return AccountsApiClient(base_url=os.getenv("ADMIN_BASE_URL"))


@pytest.fixture
def account_verify():
    return AccountVerify()


@pytest.fixture
def account_steps(accounts_api_client):
    return AccountSteps(accounts_api_client)


@pytest.fixture
def crud_account(account_steps, request, account_verify, crud_pool):
    timestamp = get_timestamp()
    account_request_data = {
        "name": f"autotests_account_{timestamp}",
        "tenant": "autotests",
        "description": "Test account for CRUD autotests",
        "pool_id": crud_pool.id,
        "communication_channel": "llm-qa",
        "communication_email": "test@example.com",
    }
    created_account = account_steps.get_account(
        account_steps.create_account(account_request_data)
    )
    account_verify.account_data(
        created_account, created_account.model_copy(update=account_request_data)
    )

    yield created_account

    try:
        account_steps.delete_account(created_account)
    except Exception as e:
        if "400" not in str(e):
            raise


@pytest.fixture
def providers_api_client():
    return ProvidersApiClient(base_url=os.getenv("ADMIN_BASE_URL"))


@pytest.fixture
def provider_verify():
    return ProviderVerify()


@pytest.fixture
def provider_steps(providers_api_client):
    return ProviderSteps(providers_api_client)


@pytest.fixture
def provider_test():
    return ProviderData(id=3, name="test", check_pd=False, is_disabled=False)


@pytest.fixture
def provider_api_keys_api_client():
    return ProviderApiKeysApiClient(base_url=os.getenv("ADMIN_BASE_URL"))


@pytest.fixture
def provider_api_key_verify():
    return ProviderApiKeyVerify()


@pytest.fixture
def provider_api_key_steps(provider_api_keys_api_client):
    return ProviderApiKeySteps(provider_api_keys_api_client)


@pytest.fixture
def crud_provider_api_key(
    provider_api_key_steps, provider_api_key_verify, provider_test, crud_pool
):
    timestamp = get_timestamp()
    key_request_data = {
        "api_key": f"test_api_key_for_crud_{timestamp}",
        "pool_id": crud_pool.id,
        "url": "https://test-provider-api.example.com",
    }
    key_id = provider_api_key_steps.create_provider_api_key(
        provider_test, key_request_data
    )
    created_key = ProviderApiKeyData(
        id=key_id,
        provider_id=provider_test.id,
        api_key=f"test_api_key_for_crud_{timestamp}",
        pool_id=crud_pool.id,
        url="https://test-provider-api.example.com",
    )

    yield created_key

    try:
        provider_api_key_steps.delete_provider_api_key(created_key)
    except Exception as e:
        if "500" not in str(e):
            raise


@pytest.fixture
def account_api_keys_api_client():
    return AccountApiKeysApiClient(base_url=os.getenv("ADMIN_BASE_URL"))


@pytest.fixture
def account_api_key_verify():
    return AccountApiKeyVerify()


@pytest.fixture
def account_api_key_steps(account_api_keys_api_client):
    return AccountApiKeySteps(account_api_keys_api_client)


@pytest.fixture
def chat_completions_api_client():
    return ChatCompletionsApiClient(base_url=os.getenv("PROXY_BASE_URL"))


@pytest.fixture
def chat_completions_verify():
    return ChatCompletionsVerify()


@pytest.fixture
def chat_completions_steps(chat_completions_api_client):
    return ChatCompletionsSteps(chat_completions_api_client)


@pytest.fixture
def crud_account_api_key(
    account_api_key_steps, account_api_key_verify, crud_account, crud_pool
):
    timestamp = get_timestamp()
    key_request_data = {
        "description": "autotest api key",
        "name": f"test_api_key_for_crud_{timestamp}",
        "email": crud_account.communication_email,
    }
    wrapped_key = account_api_key_steps.create_account_api_key(
        crud_account, key_request_data
    )
    created_key = account_api_key_steps.get_account_api_key(
        crud_account, wrapped_key.id
    )

    account_api_key_verify.account_api_key_data(
        created_key, created_key.model_copy(update=key_request_data)
    )

    yield created_key

    try:
        account_api_key_steps.delete_account_api_key(created_key)
    except Exception as e:
        if "500" not in str(e):
            raise


@pytest.fixture
def quotas_api_client():
    return QuotasApiClient(base_url=os.getenv("ADMIN_BASE_URL"))


@pytest.fixture
def quota_verify():
    return QuotaVerify()


@pytest.fixture
def quota_steps(quotas_api_client):
    return QuotaSteps(quotas_api_client)


@pytest.fixture
def crud_quota(quota_steps, request, quota_verify, crud_account, crud_model):
    quota_request_data = {
        "account_id": crud_account.id,
        "model_id": crud_model.id,
        "tpm": 100,
    }
    quota_id = quota_steps.create_quota(quota_request_data)
    created_quota = quota_steps.get_quota(
        QuotaData(
            id=quota_id, account_id=crud_account.id, model_id=crud_model.id, tpm=100
        )
    )
    quota_verify.quota_data(
        created_quota, created_quota.model_copy(update=quota_request_data)
    )

    yield created_quota

    try:
        quota_steps.delete_quota(created_quota, expected_status_code=400)
    except Exception as e:
        if "400" not in str(e):
            raise


@pytest.fixture
def access_rules_api_client():
    return AccessRulesApiClient(base_url=os.getenv("ADMIN_BASE_URL"))


@pytest.fixture
def access_rule_verify():
    return AccessRuleVerify()


@pytest.fixture
def access_rule_steps(access_rules_api_client):
    return AccessRuleSteps(access_rules_api_client)


@pytest.fixture
def crud_access_rule(
    access_rule_steps,
    request,
    access_rule_verify,
    crud_account,
    provider_test,
    crud_provider_api_key,
):
    timestamp = get_timestamp()
    access_rule_request_data = {
        "account_id": crud_account.id,
        "name": f"CRUD Access Rule {timestamp}",
        "provider_api_key_id": crud_provider_api_key.id,
        "provider_id": provider_test.id,
        "type": AccessRuleType.KEY_MAPPING.value,
    }

    rule_id = access_rule_steps.create_access_rule(access_rule_request_data)
    created_rule = AccessRuleData(
        id=rule_id,
        account_id=crud_account.id,
        name=f"CRUD Access Rule {timestamp}",
        provider_id=provider_test.id,
        provider_api_key_id=crud_provider_api_key.id,
        type=AccessRuleType.KEY_MAPPING.value,
    )

    yield created_rule

    try:
        access_rule_steps.delete_access_rule(created_rule)
    except Exception as e:
        if "400" not in str(e):
            raise
