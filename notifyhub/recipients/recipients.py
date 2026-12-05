from __future__ import annotations
from abc import ABC, abstractmethod
from dataclasses import dataclass


class Recipient(ABC):
    """Pattern: Composite (Bonus) — foydalanuvchi (User) va guruh (Group) ni yagona interfeysda birlashtiradi."""

    @abstractmethod
    def get_users(self) -> list[User]:
        """Qabul qiluvchi tarkibidagi barcha foydalanuvchilarni rekursiv qaytaradi."""


@dataclass
class User(Recipient):
    """Composite Leaf — yakuniy foydalanuvchi."""
    name: str
    contact: str

    def get_users(self) -> list[User]:
        return [self]


class Group(Recipient):
    """Composite Composite — ichida User va boshqa Group obyektlarini saqlay oladi."""

    def __init__(self, name: str) -> None:
        self.name = name
        self._members: list[Recipient] = []

    def add(self, member: Recipient) -> Group:
        self._members.append(member)
        return self

    def get_users(self) -> list[User]:
        users: list[User] = []
        for member in self._members:
            users.extend(member.get_users())
        return users