"""Represent command execution results."""

from dataclasses import dataclass

from rich.console import RenderableType


@dataclass(frozen=True)
class CommandResult:
    """Return command output, mutation state, or an unformatted error."""

    output: RenderableType | None = None
    changed: bool = False
    error_message: str | None = None
