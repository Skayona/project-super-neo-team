"""Load and save assistant data."""

from dataclasses import dataclass, field

from assistant.contacts import AddressBook
from assistant.notes import Notebook
from assistant.storage import (
    load_address_book,
    load_notebook,
    save_address_book,
    save_notebook,
)


@dataclass
class AssistantContext:
    """Keep the assistant's contact book and notebook together."""

    address_book: AddressBook
    notebook: Notebook
    load_warnings: list[str] = field(default_factory=list)

    @classmethod
    def load(cls) -> "AssistantContext":
        """Load the address book and notebook."""
        address_book_result = load_address_book()
        notebook_result = load_notebook()
        return cls(
            address_book=address_book_result.value,
            notebook=notebook_result.value,
            load_warnings=[
                *address_book_result.warnings,
                *notebook_result.warnings,
            ],
        )

    def save_all(self) -> None:
        """Save the address book and notebook."""
        save_address_book(self.address_book)
        save_notebook(self.notebook)
