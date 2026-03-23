from __future__ import annotations
from typing import Optional, List
from .gender import Gender


class Person:
    """
    Represents a person in the family tree.

    Each person has a name, gender, an optional spouse, optional parents,
    and a list of children maintained in insertion order.
    """

    def __init__(self, name: str, gender: Gender) -> None:
        self.name: str = name
        self.gender: Gender = gender
        self.spouse: Optional[Person] = None
        self.mother: Optional[Person] = None
        self.father: Optional[Person] = None
        self._children: List[Person] = []

    # ── Properties ────────────────────────────────────────────────────────────

    @property
    def children(self) -> List[Person]:
        """Return a snapshot of the children list to prevent external mutation."""
        return list(self._children)

    def is_male(self) -> bool:
        return self.gender == Gender.MALE

    def is_female(self) -> bool:
        return self.gender == Gender.FEMALE

    # ── Relationship builders ─────────────────────────────────────────────────

    def set_spouse(self, other: Person) -> None:
        """Bidirectionally link two people as spouses."""
        self.spouse = other
        other.spouse = self

    def add_child(self, child: Person) -> None:
        """
        Add a child, setting parent references on the child.

        If this person has a spouse, the child is added to the spouse's
        children list as well.
        """
        if self.is_female():
            child.mother = self
            child.father = self.spouse       # may be None
        else:
            child.father = self
            child.mother = self.spouse       # may be None

        if child not in self._children:
            self._children.append(child)

        if self.spouse is not None and child not in self.spouse._children:
            self.spouse._children.append(child)

    def get_siblings(self) -> List[Person]:
        """Return all people sharing the same mother, excluding self."""
        if self.mother is None:
            return []
        return [c for c in self.mother.children if c.name != self.name]

    # ── Dunder methods ────────────────────────────────────────────────────────

    def __repr__(self) -> str:
        return f"Person(name={self.name!r}, gender={self.gender.value!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Person):
            return False
        return self.name == other.name

    def __hash__(self) -> int:
        return hash(self.name)
