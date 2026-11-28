"""Shared immutable value types used by domain modules (T-004)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import UTC, datetime
from decimal import ROUND_HALF_EVEN, Decimal, InvalidOperation

DecimalInput = Decimal | str | int


class CurrencyMismatch(ValueError):
    """Raised when monetary values with different currencies are combined."""


class UnitMismatch(ValueError):
    """Raised when quantities with incompatible units are combined."""


def _as_decimal(value: DecimalInput, field_name: str) -> Decimal:
    if isinstance(value, float):
        raise TypeError(f"{field_name} must use a decimal value, not float")
    if not isinstance(value, Decimal | str | int):
        raise TypeError(f"{field_name} must use a decimal-compatible value")
    try:
        result = value if isinstance(value, Decimal) else Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"Invalid decimal value for {field_name}") from exc
    if not result.is_finite():
        raise ValueError(f"{field_name} must be finite")
    return result


@dataclass(frozen=True)
class Money:
    """Exact monetary value with a three-letter ISO-style currency code."""

    amount: DecimalInput
    currency: str = "USD"

    def __post_init__(self) -> None:
        if not re.fullmatch(r"[A-Z]{3}", self.currency):
            raise ValueError("currency must contain three uppercase letters")
        amount = _as_decimal(self.amount, "amount").quantize(
            Decimal("0.01"), rounding=ROUND_HALF_EVEN
        )
        object.__setattr__(self, "amount", amount)

    @classmethod
    def zero(cls, currency: str = "USD") -> Money:
        """Create a zero amount in the requested currency."""
        return cls(Decimal("0"), currency)

    def _require_same_currency(self, other: Money) -> None:
        if self.currency != other.currency:
            raise CurrencyMismatch(
                f"Cannot combine {self.currency} with {other.currency}"
            )

    def __add__(self, other: object) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        self._require_same_currency(other)
        return Money(Decimal(self.amount) + Decimal(other.amount), self.currency)

    def __sub__(self, other: object) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        self._require_same_currency(other)
        return Money(Decimal(self.amount) - Decimal(other.amount), self.currency)

    def __mul__(self, multiplier: DecimalInput) -> Money:
        factor = _as_decimal(multiplier, "multiplier")
        return Money(Decimal(self.amount) * factor, self.currency)

    def __rmul__(self, multiplier: DecimalInput) -> Money:
        return self * multiplier


@dataclass(frozen=True)
class Quantity:
    """Decimal quantity paired with an explicit unit of measure."""

    value: DecimalInput
    unit: str

    def __post_init__(self) -> None:
        if not self.unit.strip():
            raise ValueError("unit cannot be empty")
        object.__setattr__(self, "value", _as_decimal(self.value, "value"))

    def _require_same_unit(self, other: Quantity) -> None:
        if self.unit != other.unit:
            raise UnitMismatch(f"Cannot combine {self.unit} with {other.unit}")

    def __add__(self, other: object) -> Quantity:
        if not isinstance(other, Quantity):
            return NotImplemented
        self._require_same_unit(other)
        return Quantity(Decimal(self.value) + Decimal(other.value), self.unit)

    def __sub__(self, other: object) -> Quantity:
        if not isinstance(other, Quantity):
            return NotImplemented
        self._require_same_unit(other)
        return Quantity(Decimal(self.value) - Decimal(other.value), self.unit)

    def convert(self, target_unit: str, factor: DecimalInput) -> Quantity:
        """Convert units using the count of source units in one target unit."""
        if not target_unit.strip():
            raise ValueError("target unit cannot be empty")
        conversion_factor = _as_decimal(factor, "factor")
        if conversion_factor <= 0:
            raise ValueError("factor must be greater than zero")
        return Quantity(Decimal(self.value) / conversion_factor, target_unit)


@dataclass(frozen=True, order=True)
class UtcDateTime:
    """Timezone-aware datetime normalized to UTC."""

    value: datetime

    def __post_init__(self) -> None:
        if self.value.tzinfo is None or self.value.utcoffset() is None:
            raise ValueError("datetime must include timezone information")
        object.__setattr__(self, "value", self.value.astimezone(UTC))

    def isoformat(self) -> str:
        """Return the normalized ISO-8601 representation."""
        return self.value.isoformat()


@dataclass(frozen=True)
class VersionRef:
    """Reference to one immutable version of a domain document."""

    entity_id: str
    version: int

    def __post_init__(self) -> None:
        if not self.entity_id.strip():
            raise ValueError("entity_id cannot be empty")
        if isinstance(self.version, bool) or not isinstance(self.version, int):
            raise ValueError("version must be an integer")
        if self.version < 1:
            raise ValueError("version must be greater than zero")


@dataclass(frozen=True)
class ErrorCode:
    """Stable machine-readable domain error code."""

    module: str
    number: int

    def __post_init__(self) -> None:
        if not re.fullmatch(r"[A-Z]{3,4}", self.module):
            raise ValueError("module must contain 3 or 4 uppercase letters")
        if isinstance(self.number, bool) or not isinstance(self.number, int):
            raise ValueError("number must be an integer")
        if not 1 <= self.number <= 999:
            raise ValueError("number must be between 1 and 999")

    def __str__(self) -> str:
        return f"ERR-{self.module}-{self.number:03d}"
