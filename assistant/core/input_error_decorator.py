"""Convert command errors into user-facing results."""

from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

from rich.console import RenderableType

from assistant.core.command_result import CommandResult
from assistant.core.exceptions import AssistantError, UsageError

P = ParamSpec("P")
R = TypeVar("R", bound=CommandResult | RenderableType)


def failed(message: str) -> CommandResult:
    """Build a failed command result without presentation formatting."""
    return CommandResult(changed=False, error_message=message)


def input_error(func: Callable[P, R]) -> Callable[P, CommandResult]:
    """Wrap a handler with input error conversion."""

    @wraps(func)
    def inner(*args: P.args, **kwargs: P.kwargs) -> CommandResult:
        try:
            result = func(*args, **kwargs)
        except UsageError:
            raise
        except AssistantError as e:
            return failed(e.message)
        except IndexError:
            raise UsageError("Недостатньо аргументів.") from None
        except ValueError as e:
            if "not enough values to unpack" in str(e):
                raise UsageError("Недостатньо аргументів.") from None
            raise

        if isinstance(result, CommandResult):
            return result

        return CommandResult(result, changed=True)

    return inner
