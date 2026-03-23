"""
Relationship resolver — Strategy Pattern.

Each relationship is a pure function:  Person -> List[Person]

To add a new relationship in the future, simply:
  1. Define a new function below.
  2. Register it in RELATIONSHIP_HANDLERS.

No changes to any other module are needed (Open/Closed Principle).
"""

from __future__ import annotations
from typing import List, Callable, Dict, TYPE_CHECKING

if TYPE_CHECKING:
    from .person import Person

RelationshipFn = Callable[["Person"], List["Person"]]


# ── Relationship functions ────────────────────────────────────────────────────

def get_siblings(person: "Person") -> List["Person"]:
    """All people sharing the same mother."""
    return person.get_siblings()


def get_sons(person: "Person") -> List["Person"]:
    """Male children."""
    return [c for c in person.children if c.is_male()]


def get_daughters(person: "Person") -> List["Person"]:
    """Female children."""
    return [c for c in person.children if c.is_female()]


def get_maternal_aunt(person: "Person") -> List["Person"]:
    """Mother's sisters."""
    if person.mother is None:
        return []
    return [s for s in person.mother.get_siblings() if s.is_female()]


def get_maternal_uncle(person: "Person") -> List["Person"]:
    """Mother's brothers."""
    if person.mother is None:
        return []
    return [s for s in person.mother.get_siblings() if s.is_male()]


def get_paternal_aunt(person: "Person") -> List["Person"]:
    """Father's sisters."""
    if person.father is None:
        return []
    return [s for s in person.father.get_siblings() if s.is_female()]


def get_paternal_uncle(person: "Person") -> List["Person"]:
    """Father's brothers."""
    if person.father is None:
        return []
    return [s for s in person.father.get_siblings() if s.is_male()]


def get_sister_in_law(person: "Person") -> List["Person"]:
    """Spouse's sisters + wives of male siblings."""
    result: List["Person"] = []

    # Spouse's sisters
    if person.spouse is not None:
        result.extend(s for s in person.spouse.get_siblings() if s.is_female())

    # Wives of male siblings
    for sibling in person.get_siblings():
        if (
            sibling.is_male()
            and sibling.spouse is not None
            and sibling.spouse.is_female()
            and sibling.spouse not in result
        ):
            result.append(sibling.spouse)

    return result


def get_brother_in_law(person: "Person") -> List["Person"]:
    """Spouse's brothers + husbands of female siblings."""
    result: List["Person"] = []

    # Spouse's brothers
    if person.spouse is not None:
        result.extend(s for s in person.spouse.get_siblings() if s.is_male())

    # Husbands of female siblings
    for sibling in person.get_siblings():
        if (
            sibling.is_female()
            and sibling.spouse is not None
            and sibling.spouse.is_male()
            and sibling.spouse not in result
        ):
            result.append(sibling.spouse)

    return result


# ── Strategy registry ─────────────────────────────────────────────────────────
# Extending the system is as simple as adding a new entry here.
RELATIONSHIP_HANDLERS: Dict[str, RelationshipFn] = {
    "Siblings":        get_siblings,
    "Son":             get_sons,
    "Daughter":        get_daughters,
    "Maternal-Aunt":   get_maternal_aunt,
    "Maternal-Uncle":  get_maternal_uncle,
    "Paternal-Aunt":   get_paternal_aunt,
    "Paternal-Uncle":  get_paternal_uncle,
    "Sister-In-Law":   get_sister_in_law,
    "Brother-In-Law":  get_brother_in_law,
}
