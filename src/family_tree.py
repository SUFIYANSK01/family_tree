from __future__ import annotations
from typing import Optional, Dict
from .person import Person
from .gender import Gender
from .relationships import RELATIONSHIP_HANDLERS


class FamilyTree:
    """
    Manages the family tree data structure.

    Responsibilities:
    - Registering persons (used internally by the seeder).
    - Adding children through mothers (public command API).
    - Querying relationships between family members.

    All members are stored in an internal dictionary keyed by name,
    giving O(1) lookup while preserving insertion order (Python 3.7+).
    """

    def __init__(self) -> None:
        self._members: Dict[str, Person] = {}

    # ── Internal building API (used by the seeder) ────────────────────────────

    def add_person(self, name: str, gender: Gender) -> Person:
        """
        Register a new person in the tree registry.

        Raises:
            ValueError: if a person with the same name already exists.
        """
        if name in self._members:
            raise ValueError(
                f"Person '{name}' already exists in the family tree."
            )
        person = Person(name, gender)
        self._members[name] = person
        return person

    def set_spouse(self, name1: str, name2: str) -> None:
        """Bidirectionally link two members as spouses."""
        p1 = self._get_or_raise(name1)
        p2 = self._get_or_raise(name2)
        p1.set_spouse(p2)

    # ── Public command API ────────────────────────────────────────────────────

    def find(self, name: str) -> Optional[Person]:
        """Return a person by name, or None if not found."""
        return self._members.get(name)

    def add_child(self, mother_name: str, child_name: str, gender: Gender) -> str:
        """
        Add a child to the family tree through the mother.

        Returns:
            "CHILD_ADDED"            — success.
            "PERSON_NOT_FOUND"       — the mother does not exist in the tree.
            "CHILD_ADDITION_FAILED"  — the named person is male, or the child
                                       name is already taken.
        """
        mother = self.find(mother_name)

        if mother is None:
            return "PERSON_NOT_FOUND"

        if mother.is_male():
            return "CHILD_ADDITION_FAILED"

        if child_name in self._members:
            return "CHILD_ADDITION_FAILED"

        child = Person(child_name, gender)
        mother.add_child(child)
        self._members[child_name] = child
        return "CHILD_ADDED"

    def get_relationship(self, name: str, relationship: str) -> str:
        """
        Find all people related to the named person by the given relationship.

        Returns:
            Space-separated names (in insertion order), or one of:
            "NONE"                    — no relatives found for this relationship.
            "PERSON_NOT_FOUND"        — the named person does not exist.
            "RELATIONSHIP_NOT_FOUND"  — the relationship type is not supported.
        """
        person = self.find(name)

        if person is None:
            return "PERSON_NOT_FOUND"

        handler = RELATIONSHIP_HANDLERS.get(relationship)
        if handler is None:
            return "RELATIONSHIP_NOT_FOUND"

        related = handler(person)
        if not related:
            return "NONE"

        return " ".join(p.name for p in related)

    # ── Private helpers ───────────────────────────────────────────────────────

    def _get_or_raise(self, name: str) -> Person:
        person = self.find(name)
        if person is None:
            raise ValueError(f"Person '{name}' not found in the family tree.")
        return person
