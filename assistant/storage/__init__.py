"""Storage layer for the Personal Assistant application."""

from assistant.storage.storage import (
    load_address_book,
    load_notebook,
    save_address_book,
    save_notebook,
)

__all__ = [
    "load_address_book",
    "load_notebook",
    "save_address_book",
    "save_notebook",
]
