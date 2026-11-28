"""T-004: unit tests for shared domain value types."""

from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal

import pytest

from aktual.core.values import (
    CurrencyMismatch,
    ErrorCode,
    Money,
    Quantity,
    UnitMismatch,
    UtcDateTime,
    VersionRef,
)


def test_money_accepts_decimal_and_string_and_quantizes_half_even() -> None:
    assert Money("2.345", "USD").amount == Decimal("2.34")
    assert Money(Decimal("2.355"), "USD").amount == Decimal("2.36")
    assert Money(10, "USD").amount == Decimal("10.00")


def test_money_rejects_floats() -> None:
    with pytest.raises(TypeError, match="decimal"):
        Money(10.25, "USD")  # type: ignore[arg-type]


def test_money_rejects_invalid_currency() -> None:
    with pytest.raises(ValueError, match="currency"):
        Money("10", "usd")


def test_money_addition_and_subtraction_preserve_currency() -> None:
    total = Money("10.10") + Money("2.20")

    assert total == Money("12.30")
    assert total - Money("0.30") == Money("12.00")


def test_money_rejects_arithmetic_across_currencies() -> None:
    with pytest.raises(CurrencyMismatch):
        _ = Money("10", "USD") + Money("10", "EUR")

    with pytest.raises(CurrencyMismatch):
        _ = Money("10", "USD") - Money("10", "EUR")


def test_money_multiplication_rounds_exactly_and_rejects_float_multiplier() -> None:
    assert Money("10.00") * Decimal("0.333") == Money("3.33")
    assert Money("10.00") * 2 == Money("20.00")

    with pytest.raises(TypeError, match="decimal"):
        _ = Money("10.00") * 0.25


def test_money_zero_uses_requested_currency() -> None:
    assert Money.zero("USD") == Money("0")


def test_quantity_addition_requires_same_unit() -> None:
    assert Quantity("10", "mm") + Quantity("5", "mm") == Quantity("15", "mm")

    with pytest.raises(UnitMismatch):
        _ = Quantity("1", "m") + Quantity("10", "mm")


def test_quantity_converts_using_explicit_factor() -> None:
    converted = Quantity("1500", "mm").convert("m", Decimal("1000"))

    assert converted == Quantity("1.5", "m")


def test_quantity_rejects_float_and_invalid_conversion_factor() -> None:
    with pytest.raises(TypeError, match="decimal"):
        Quantity(1.5, "m")  # type: ignore[arg-type]

    with pytest.raises(ValueError, match="factor"):
        Quantity("10", "mm").convert("m", Decimal("0"))


def test_utc_datetime_normalizes_offset_to_utc() -> None:
    source = datetime(2026, 1, 1, 12, 0, tzinfo=timezone(timedelta(hours=2)))

    value = UtcDateTime(source)

    assert value.value == datetime(2026, 1, 1, 10, 0, tzinfo=UTC)
    assert value.isoformat() == "2026-01-01T10:00:00+00:00"


def test_utc_datetime_rejects_naive_datetime() -> None:
    with pytest.raises(ValueError, match="timezone"):
        UtcDateTime(datetime(2026, 1, 1, 12, 0))


def test_version_ref_requires_entity_and_positive_version() -> None:
    assert VersionRef("quote-01", 2) == VersionRef("quote-01", 2)

    with pytest.raises(ValueError):
        VersionRef("", 1)

    with pytest.raises(ValueError):
        VersionRef("quote-01", 0)


def test_error_code_has_stable_machine_readable_format() -> None:
    assert str(ErrorCode("SAL", 4)) == "ERR-SAL-004"

    with pytest.raises(ValueError):
        ErrorCode("sales", 4)

    with pytest.raises(ValueError):
        ErrorCode("SAL", 0)
