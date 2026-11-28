"""Expose general command builders and handlers."""

from assistant.general.command_keys import GeneralCommandKeys
from assistant.general.handlers_registry import (
    build_commands,
    exit_handler,
)

build_general_commands = build_commands

__all__ = [
    "build_commands",
    "build_general_commands",
    "exit_handler",
    "GeneralCommandKeys",
]
