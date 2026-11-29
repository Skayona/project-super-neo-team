"""Persist contacts and notes as JSON."""

import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Any

from assistant.contacts import AddressBook
from assistant.core import AssistantError, DeserializationResult
from assistant.notes import Notebook

STORAGE_DIR = Path.home() / "assistant_storage"
CONTACTS_FILE = STORAGE_DIR / "address_book.json"
NOTES_FILE = STORAGE_DIR / "notebook.json"


def save_address_book(
    book: AddressBook, file_path: Path = CONTACTS_FILE
) -> None:
    """Save the address book as JSON."""
    save_json(book.to_dict(), file_path)


def load_address_book(
    file_path: Path = CONTACTS_FILE,
) -> DeserializationResult[AddressBook]:
    """Load the address book from JSON."""
    try:
        return AddressBook.from_dict(load_json(file_path))
    except FileNotFoundError:
        return DeserializationResult(AddressBook())
    except (OSError, ValueError, KeyError, TypeError, AssistantError):
        return DeserializationResult(
            AddressBook(),
            (
                "Файл адресної книги пошкоджено або недоступний. "
                "Завантажено порожню книгу.",
            ),
        )


def save_notebook(notebook: Notebook, file_path: Path = NOTES_FILE) -> None:
    """Save the notebook as JSON."""
    save_json(notebook.to_dict(), file_path)


def load_notebook(
    file_path: Path = NOTES_FILE,
) -> DeserializationResult[Notebook]:
    """Load the notebook from JSON."""
    try:
        return Notebook.from_dict(load_json(file_path))
    except FileNotFoundError:
        return DeserializationResult(Notebook())
    except (OSError, ValueError, KeyError, TypeError, AssistantError):
        return DeserializationResult(
            Notebook(),
            (
                "Файл нотаток пошкоджено або недоступний. "
                "Завантажено порожній нотатник.",
            ),
        )


def save_json(data: object, file_path: Path) -> None:
    """Write JSON data to a file atomically."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    handle = NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=file_path.parent, delete=False
    )
    temp_path = Path(handle.name)
    try:
        with handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
        os.replace(temp_path, file_path)
    finally:
        temp_path.unlink(missing_ok=True)


def load_json(file_path: Path) -> dict[str, Any]:
    """Load a JSON object from a file."""
    with file_path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("Очікувався JSON-обʼєкт.")
    return data
