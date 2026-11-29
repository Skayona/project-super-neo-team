"""Represent a deserialized value and non-fatal data messages."""

from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class DeserializationResult(Generic[T]):
    """Return a value together with messages about skipped or damaged data."""

    value: T
    warnings: tuple[str, ...] = ()
