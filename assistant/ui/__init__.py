"""Adds UX for the users."""

from assistant.ui.completer import init_assistant_completer
from assistant.ui.contact_commands import build_contacts_commands
from assistant.ui.note_commands import build_notes_commands
from assistant.ui.views import (
    format_card,
    format_command_card,
    format_error,
    format_help,
    format_info,
    format_success,
    format_table,
    format_warn,
    format_welcome,
)

__all__ = [
    "init_assistant_completer",
    "format_info",
    "format_success",
    "format_error",
    "format_card",
    "format_table",
    "format_help",
    "format_warn",
    "format_welcome",
    "format_command_card",
    "build_contacts_commands",
    "build_notes_commands",
]
