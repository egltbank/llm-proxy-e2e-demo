import os
import sys
import logging
from dotenv import load_dotenv
from openfeature import api
from thermostat_openfeature_provider import ThermostatProvider
from thermostat_openfeature_provider.config import Config, Parameter
import datetime


class ThermostatFlagFetcher:
    def __init__(self, custom_flags=None):
        load_dotenv()

        self.thermostat_url = os.getenv("THERMOSTAT_URL")
        self.sdk_id = os.getenv("THERMOSTAT_SDK_ID")

        if not self.thermostat_url or not self.sdk_id:
            raise ValueError(
                "THERMOSTAT_URL and THERMOSTAT_SDK_ID environment variables must be set"
            )

        # Configure logging with force=True to override any existing config
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            stream=sys.stdout,  # Explicitly use stdout
            force=True,  # Override any existing configuration
        )

        # Disable output buffering for immediate log visibility
        (
            sys.stdout.reconfigure(line_buffering=True)
            if hasattr(sys.stdout, "reconfigure")
            else None
        )

        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(logging.INFO)

        # Also log to stderr as a fallback (some CI systems capture this differently)
        if not any(isinstance(h, logging.StreamHandler) for h in self.logger.handlers):
            console_handler = logging.StreamHandler(sys.stderr)
            console_handler.setLevel(logging.INFO)
            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)

        # Add startup log to verify logging is working
        self.logger.info("=" * 50)
        self.logger.info("ThermostatFlagFetcher initializing")
        self.logger.info(f"Thermostat URL: {self.thermostat_url}")
        self.logger.info(
            f"SDK ID: {self.sdk_id[:8]}..." if self.sdk_id else "SDK ID: None"
        )
        self.logger.info("=" * 50)

        self.default_flags = [
            Parameter("enable_openai_tests", "boolean"),
            Parameter("enable_azure_tests", "boolean"),
            Parameter("enable_tgpt_tests", "boolean"),
            Parameter("enable_openrouter_tests", "boolean"),
            Parameter("enable_perplexity_tests", "boolean"),
            Parameter("enable_anthropic_tests", "boolean"),
        ]

        self.flags = custom_flags if custom_flags else self.default_flags
        self.logger.info(f"Configured {len(self.flags)} flags")

        self.client = None
        self.provider = None

    def initialize(self):
        """Initialize the Thermostat provider and client."""
        self.logger.info("Starting Thermostat provider initialization...")

        try:
            config = Config(
                self.thermostat_url,
                self.sdk_id,
                self.flags,
                wait_for_init=True,
                http_request_timeout=datetime.timedelta(seconds=10),
                update_interval=datetime.timedelta(seconds=60),
            )

            self.logger.info("Config created, initializing provider...")
            self.provider = ThermostatProvider(config)

            self.logger.info("Setting provider in OpenFeature API...")
            api.set_provider(self.provider)

            self.logger.info("Getting OpenFeature client...")
            self.client = api.get_client()

            self.logger.info("✓ Thermostat provider initialized successfully")
            return True

        except Exception as e:
            self.logger.error(
                f"✗ Failed to initialize Thermostat provider: {e}", exc_info=True
            )
            # Also print to stdout/stderr directly as a fallback
            print(
                f"ERROR: Failed to initialize Thermostat provider: {e}", file=sys.stderr
            )
            return False

    def get_string_flag(self, flag_name: str, default_value: str = ""):
        if not self.client:
            self.logger.error("Client not initialized. Call initialize() first.")
            print(
                f"ERROR: Client not initialized for flag '{flag_name}'", file=sys.stderr
            )
            return default_value

        try:
            self.logger.info(f"Fetching string flag '{flag_name}'...")
            flag_value = self.client.get_string_value(flag_name, default_value)
            self.logger.info(f"✓ String flag '{flag_name}' = '{flag_value}'")
            return flag_value
        except Exception as e:
            self.logger.error(
                f"✗ Error fetching string flag '{flag_name}': {e}", exc_info=True
            )
            print(f"ERROR fetching flag '{flag_name}': {e}", file=sys.stderr)
            return default_value

    def get_int_flag(self, flag_name: str, default_value: int = 0):
        if not self.client:
            self.logger.error("Client not initialized. Call initialize() first.")
            print(
                f"ERROR: Client not initialized for flag '{flag_name}'", file=sys.stderr
            )
            return default_value

        try:
            self.logger.info(f"Fetching integer flag '{flag_name}'...")
            flag_value = self.client.get_integer_value(flag_name, default_value)
            self.logger.info(f"✓ Integer flag '{flag_name}' = {flag_value}")
            return flag_value
        except Exception as e:
            self.logger.error(
                f"✗ Error fetching integer flag '{flag_name}': {e}", exc_info=True
            )
            print(f"ERROR fetching flag '{flag_name}': {e}", file=sys.stderr)
            return default_value

    def get_json_flag(self, flag_name: str, default_value: dict = None):
        if default_value is None:
            default_value = {}

        if not self.client:
            self.logger.error("Client not initialized. Call initialize() first.")
            print(
                f"ERROR: Client not initialized for flag '{flag_name}'", file=sys.stderr
            )
            return default_value

        try:
            self.logger.info(f"Fetching JSON flag '{flag_name}'...")
            flag_value = self.client.get_object_value(flag_name, default_value)
            self.logger.info(f"✓ JSON flag '{flag_name}' = {flag_value}")
            return flag_value
        except Exception as e:
            self.logger.error(
                f"✗ Error fetching JSON flag '{flag_name}': {e}", exc_info=True
            )
            print(f"ERROR fetching flag '{flag_name}': {e}", file=sys.stderr)
            return default_value

    def get_flag_value(self, flag_name: str, default_value=False):
        if not self.client:
            self.logger.error("Client not initialized. Call initialize() first.")
            print(
                f"ERROR: Client not initialized for flag '{flag_name}'", file=sys.stderr
            )
            return default_value

        try:
            self.logger.info(f"Fetching boolean flag '{flag_name}'...")
            flag_value = self.client.get_boolean_value(flag_name, default_value)
            self.logger.info(f"✓ Boolean flag '{flag_name}' = {flag_value}")
            return flag_value
        except Exception as e:
            self.logger.error(
                f"✗ Error fetching boolean flag '{flag_name}': {e}", exc_info=True
            )
            print(f"ERROR fetching flag '{flag_name}': {e}", file=sys.stderr)
            return default_value
