#!/usr/bin/env python3
"""Script to delete models whose name starts with 'CRUD'.

Usage:
  scripts/cleanup_crud_models.py [--dry-run] [--confirm]

Options:
  --dry-run   Show what would be deleted without performing deletes.
  --confirm   Actually perform deletions (without this flag the script exits after dry-run summary).

This script re-uses the project's `ModelsApiClient` and `ModelSteps` to perform operations
so it follows the same authentication / base URL patterns as tests (reads env/config).
"""
from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path
from typing import List

# Make sure project root is on sys.path so `import config` works when script is run directly
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import config
import os

from e2e_backend.api_clients.models_api_client import ModelsApiClient
from e2e_backend.steps.model_steps import ModelSteps
from e2e_backend.schemas.models_schemas import ModelData
from e2e_backend.api_clients.accounts_api_client import AccountsApiClient
from e2e_backend.steps.account_steps import AccountSteps
from e2e_backend.schemas.accounts_schemas import AccountData
from e2e_backend.api_clients.quotas_api_client import QuotasApiClient
from e2e_backend.steps.quota_steps import QuotaSteps
from e2e_backend.schemas.quotas_schemas import QuotaData

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("cleanup_crud_models")


def fetch_all_models(steps: ModelSteps) -> List[ModelData]:
    all_models: List[ModelData] = []
    limit = 250
    offset = None

    while True:
        models = steps.get_models_list(limit=limit, offset=offset)
        if not models:
            break
        all_models.extend(models)
        if len(models) < limit:
            break
        offset = (offset or 0) + limit

    return all_models


def fetch_all_accounts(steps: AccountSteps, tenant: str = "autotests") -> List[AccountData]:
    all_accounts: List[AccountData] = []
    limit = 250
    offset = None

    while True:
        accounts = steps.get_accounts_list(limit=limit, offset=offset, tenant=tenant)
        if not accounts:
            break
        all_accounts.extend(accounts)
        if len(accounts) < limit:
            break
        offset = (offset or 0) + limit

    return all_accounts


def fetch_quotas_for_account(steps: QuotaSteps, account: AccountData) -> List[QuotaData]:
    try:
        return steps.get_quotas_by_account(account)
    except Exception:
        logger.exception("Failed to fetch quotas for account id=%s name=%s", account.id, account.name)
        return []


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Delete models whose name starts with 'CRUD'")
    parser.add_argument("--dry-run", action="store_true", help="Only show models that would be deleted")
    parser.add_argument(
        "--confirm",
        action="store_true",
        help="Perform deletions (required to actually delete models)",
    )
    parser.add_argument(
        "--env",
        choices=("dev", "prod"),
        default="dev",
        help="Which environment to target (affects which ADMIN_BASE_URL_* env var to use). Default: dev",
    )
    parser.add_argument(
        "--base-url",
        type=str,
        help="Admin base URL to use (overrides config or env).",
    )
    args = parser.parse_args(argv)

    # Resolve admin base URL (follow test behaviour but provide env fallbacks)
    admin_base_url = None
    if args.base_url:
        admin_base_url = args.base_url
    else:
        # Try config attribute first
        admin_base_url = getattr(config, "ADMIN_BASE_URL", None)
        # Prefer environment-specific variables
        if not admin_base_url:
            # Try current environment first
            if args.env == "dev":
                admin_base_url = os.getenv("ADMIN_BASE_URL_DEV") or os.getenv("ADMIN_BASE_URL")
            else:
                admin_base_url = os.getenv("ADMIN_BASE_URL_PROD") or os.getenv("ADMIN_BASE_URL")

            # If still not found, try to parse .env in project root (simple parser)
            if not admin_base_url:
                env_file = ROOT.joinpath('.env')
                if env_file.exists():
                    try:
                        with env_file.open('r', encoding='utf-8') as fh:
                            for line in fh:
                                line = line.strip()
                                if not line or line.startswith('#'):
                                    continue
                                if '=' not in line:
                                    continue
                                k, v = line.split('=', 1)
                                k = k.strip()
                                v = v.strip().strip('"').strip("'")
                                if k not in os.environ:
                                    os.environ[k] = v
                        # Try again after loading .env
                        if args.env == 'dev':
                            admin_base_url = os.getenv('ADMIN_BASE_URL_DEV') or os.getenv('ADMIN_BASE_URL')
                        else:
                            admin_base_url = os.getenv('ADMIN_BASE_URL_PROD') or os.getenv('ADMIN_BASE_URL')
                    except Exception as e:
                        logger.warning('Failed to read .env file: %s', e)

    if not admin_base_url:
        logger.error(
            "No ADMIN_BASE_URL found in config or environment. Set ADMIN_BASE_URL or pass --base-url."
        )
        return 3

    client = ModelsApiClient(base_url=admin_base_url)
    steps = ModelSteps(client)

    logger.info("Fetching models list...")
    models = fetch_all_models(steps)
    matching = [m for m in models if m.name.startswith("CRUD")]

    if not matching:
        logger.info("No models starting with 'CRUD' were found.")
        return 0

    logger.info("Found %d models starting with 'CRUD':", len(matching))
    for m in matching:
        logger.info(" - id=%s name=%s", m.id, m.name)

    # Prepare accounts and quotas clients/steps (use same admin base URL)
    accounts_client = AccountsApiClient(base_url=admin_base_url)
    account_steps = AccountSteps(accounts_client)

    quotas_client = QuotasApiClient(base_url=admin_base_url)
    quota_steps = QuotaSteps(quotas_client)

    # Find autotests accounts (tenant 'autotests') whose names start with autotests_account_
    logger.info("Fetching accounts in tenant 'autotests' starting with 'autotests_account_'")
    accounts = fetch_all_accounts(account_steps, tenant="autotests")
    target_accounts = [a for a in accounts if a.name.startswith("autotests_account_")]
    if target_accounts:
        logger.info("Found %d autotests accounts:", len(target_accounts))
        for a in target_accounts:
            logger.info(" - id=%s name=%s", a.id, a.name)
    else:
        logger.info("No autotests accounts found.")

    if args.dry_run or not args.confirm:
        logger.info("Dry run mode or not confirmed. To delete, re-run with --confirm")
        return 0

    # Perform deletion sequence: quotas -> accounts -> models
    errors = 0

    # 1) Delete quotas for target accounts
    for a in target_accounts:
        quotas = fetch_quotas_for_account(quota_steps, a)
        if not quotas:
            logger.info("No quotas for account id=%s name=%s", a.id, a.name)
            continue
        logger.info("Deleting %d quotas for account id=%s name=%s", len(quotas), a.id, a.name)
        for q in quotas:
            try:
                logger.info("Deleting quota id=%s for account id=%s", q.id, a.id)
                quota_steps.delete_quota(q)
            except Exception as e:
                logger.exception("Failed to delete quota id=%s: %s", q.id, e)
                errors += 1

    # 2) Delete accounts
    for a in target_accounts:
        try:
            logger.info("Deleting account id=%s name=%s", a.id, a.name)
            account_steps.delete_account(a)
        except Exception as e:
            logger.exception("Failed to delete account id=%s: %s", a.id, e)
            errors += 1

    # 3) Delete models (remaining matching models)
    for m in matching:
        try:
            logger.info("Deleting model id=%s name=%s", m.id, m.name)
            steps.delete_model(m)
        except Exception as e:
            logger.exception("Failed to delete model id=%s: %s", m.id, e)
            errors += 1

    if errors:
        logger.error("Completed with %d failures", errors)
        return 2

    logger.info("All done. Deleted %d models.", len(matching))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
