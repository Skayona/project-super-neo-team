"""Contacts package."""

from assistant.contacts.address_book import AddressBook
from assistant.contacts.command_keys import ContactCommandKeys
from assistant.contacts.fields import (
    Address,
    Birthday,
    Email,
    Name,
    Phone,
)
from assistant.contacts.handlers_registry import build_commands
from assistant.contacts.record import Record

build_contacts_commands = build_commands

__all__ = [
    "AddressBook",
    "Record",
    "build_commands",
    "build_contacts_commands",
    "ContactCommandKeys",
    "Name",
    "Phone",
    "Email",
    "Birthday",
    "Address",
]
