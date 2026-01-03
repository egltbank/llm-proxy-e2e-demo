import allure
from typing import Any, Callable, TypeVar, List

T = TypeVar("T")


class VerifyHelpers:
    @staticmethod
    @allure.step("Verify field equality")
    def verify_field_equality(
        actual_value: Any, expected_value: Any, field_name: str
    ) -> None:
        """
        Verify that the actual value equals the expected value for a specific field.

        Args:
            actual_value: The actual value to check
            expected_value: The expected value to compare against
            field_name: The name of the field being checked
        """
        assert (
            actual_value == expected_value
        ), f"{field_name} mismatch, actual: {actual_value}, expected: {expected_value}"

    @staticmethod
    @allure.step("Verify field equality if expected value is not None")
    def verify_field_equality_if_not_none(
        actual_value: Any, expected_value: Any, field_name: str
    ) -> None:
        """
        Verify that the actual value equals the expected value for a specific field,
        but only if the expected value is not None.

        Args:
            actual_value: The actual value to check
            expected_value: The expected value to compare against
            field_name: The name of the field being checked
        """
        if expected_value is not None:
            VerifyHelpers.verify_field_equality(
                actual_value, expected_value, field_name
            )

    @staticmethod
    @allure.step("Verify item in list")
    def verify_item_in_list(
        item: T,
        items_list: List[T],
        identifier_field: str,
        identifier_getter: Callable[[T], Any] = None,
    ) -> None:
        """
        Args:
            item: The item to check for in the list
            items_list: The list to check in
            identifier_field: The name of the identifier field (for error messages)
            identifier_getter: Optional function to extract the identifier from the item
                              If not provided, will use getattr(item, identifier_field)
        """
        if identifier_getter is None:
            identifier = getattr(item, identifier_field)
            actual_item = next(
                (i for i in items_list if getattr(i, identifier_field) == identifier),
                None,
            )
        else:
            identifier = identifier_getter(item)
            actual_item = next(
                (i for i in items_list if identifier_getter(i) == identifier), None
            )

        assert (
            actual_item is not None
        ), f"Item with {identifier_field} '{identifier}' not found in list"

    @staticmethod
    @allure.step("Verify item not in list")
    def verify_item_not_in_list(
        item: T,
        items_list: List[T],
        identifier_field: str,
        identifier_getter: Callable[[T], Any] = None,
    ) -> None:
        """
        Args:
            item: The item to check for in the list
            items_list: The list to check in
            identifier_field: The name of the identifier field (for error messages)
            identifier_getter: Optional function to extract the identifier from the item
                              If not provided, will use getattr(item, identifier_field)
        """
        if identifier_getter is None:
            identifier = getattr(item, identifier_field)
            assert all(
                getattr(i, identifier_field) != identifier for i in items_list
            ), f"Item with {identifier_field} '{identifier}' found in list"
        else:
            identifier = identifier_getter(item)
            assert all(
                identifier_getter(i) != identifier for i in items_list
            ), f"Item with {identifier_field} '{identifier}' found in list"

    @staticmethod
    @allure.step("Verify list is not empty")
    def verify_list_not_empty(items_list: List[Any], list_name: str) -> None:
        """
        Args:
            items_list: The list to check
            list_name: The name of the list (for error messages)
        """
        assert len(items_list) > 0, f"{list_name} should not be empty"

    @staticmethod
    def verify_field_starts_with(actual_value, prefix: str, field_name: str):
        assert actual_value.startswith(
            prefix
        ), f"{field_name} validation failed: expected to start with '{prefix}', got '{actual_value}'"

    @staticmethod
    @allure.step("Verify item is blocked")
    def verify_item_is_blocked(item: Any, block_data: dict) -> None:
        """
        Args:
            item: The item to check
            block_data: The expected block data
        """
        assert item.blocked_until == block_data.get(
            "blocked_until"
        ), f'Parameter "blocked_until": {item.blocked_until} is not equal to {block_data.get("blocked_until")}'
        assert item.block_reason == block_data.get(
            "block_reason"
        ), f'Parameter "block_reason" {item.block_reason} is not equal to {block_data.get("block_reason")}'

    @staticmethod
    @allure.step("Verify item is not blocked")
    def verify_item_is_not_blocked(
        item: Any, block_reason_empty_check: bool = False
    ) -> None:
        """
        Args:
            item: The item to check
            block_reason_empty_check: If True, checks that block_reason is empty string,
                                     otherwise checks that it's None or empty string
        """
        assert (
            item.blocked_until is None
        ), f'Parameter "blocked_until" {item.blocked_until} is not empty'

        if block_reason_empty_check:
            assert (
                item.block_reason == ""
            ), f'Parameter "block_reason" {item.block_reason} is not empty'
        else:
            assert (
                item.block_reason is None or item.block_reason == ""
            ), f'Parameter "block_reason" {item.block_reason} is not empty'
