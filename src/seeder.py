"""
Seeds the King Arthur family tree as described in the Glynac coding challenge.

Family structure (derived from the challenge diagram):

    Generation 1:  King Arthur + Queen Margaret

    Generation 2 (Margaret's biological children):
        Bill, Charlie, Percy, Ronald, Ginerva

    Generation 2 spouses (married in):
        Flora (married Bill), Audrey (married Percy),
        Helen (married Ronald), Harry (married Ginerva)

    Generation 3:
        Bill  + Flora   → Victoire, Ted, Dominique, Louis
        Percy + Audrey  → Molly, Lucy
        Ronald+ Helen   → Rose, Hugo
        Ginerva + Harry → James, Albus, Lily

    Generation 3 spouses (married in):
        Malfoy (married Rose), Darcy (married James), Alice (married Albus)

    Generation 4:
        Victoire          → Remus          (father not named in the diagram)
        Rose   + Malfoy   → Draco, Aster
        Alice  + Albus    → William, Ron, Ginny

Assumptions:
    - Darcy and Alice are NOT biological children of Ginerva+Harry; they are
      spouses who married into the family. This is confirmed by the sample
      output: GET_RELATIONSHIP Lily Sister-In-Law → "Darcy Alice".
    - Victoire's spouse is not shown in the diagram. Remus is seeded through
      Victoire; his father reference will be None.
    - Charlie has no spouse or children in the diagram.
"""

from .family_tree import FamilyTree
from .gender import Gender


def build_arthur_family() -> FamilyTree:
    """Build and return the fully seeded Arthur family tree."""
    ft = FamilyTree()
    M, F = Gender.MALE, Gender.FEMALE

    # ── Convenience aliases ───────────────────────────────────────────────────

    def p(name: str, gender: Gender) -> None:
        """Register a person."""
        ft.add_person(name, gender)

    def marry(n1: str, n2: str) -> None:
        """Link two people as spouses."""
        ft.set_spouse(n1, n2)

    def born(mother: str, child: str, gender: Gender) -> None:
        """
        Internal birth: create and add a child through the mother.
        Bypasses the public add_child validation so the seeder
        can build the pre-existing family without restriction.
        """
        mother_person = ft.find(mother)
        child_person = ft.add_person(child, gender)
        mother_person.add_child(child_person)

    # ── Generation 1 ─────────────────────────────────────────────────────────
    p("Arthur", M);   p("Margaret", F);  marry("Arthur", "Margaret")

    # ── Register spouses who marry INTO the family ───────────────────────────
    # (must be registered before marry() can link them)
    p("Flora",  F)
    p("Audrey", F)
    p("Helen",  F)
    p("Harry",  M)

    # ── Generation 2 — Margaret's biological children + link spouses ─────────
    born("Margaret", "Bill",    M);  marry("Bill", "Flora")
    born("Margaret", "Charlie", M)
    born("Margaret", "Percy",   M);  marry("Percy", "Audrey")
    born("Margaret", "Ronald",  M);  marry("Ronald", "Helen")
    born("Margaret", "Ginerva", F);  marry("Ginerva", "Harry")

    # ── Generation 3 — children of Generation 2 ──────────────────────────────

    # Bill & Flora
    born("Flora", "Victoire",  F)
    born("Flora", "Ted",       M)
    born("Flora", "Dominique", F)
    born("Flora", "Louis",     M)

    # Percy & Audrey
    born("Audrey", "Molly", F)
    born("Audrey", "Lucy",  F)

    # Ronald & Helen
    born("Helen", "Rose", F)
    born("Helen", "Hugo", M)

    # Ginerva & Harry  (Darcy and Alice are spouses, not biological children)
    born("Ginerva", "James", M)
    born("Ginerva", "Albus", M)
    born("Ginerva", "Lily",  F)

    # Spouses who married into Generation 3
    p("Malfoy", M);  marry("Malfoy", "Rose")   # Rose's husband
    p("Darcy",  F);  marry("Darcy",  "James")  # James's wife
    p("Alice",  F);  marry("Alice",  "Albus")  # Albus's wife

    # ── Generation 4 ─────────────────────────────────────────────────────────
    born("Victoire", "Remus",   M)   # Father not named in diagram
    born("Rose",     "Draco",   M)
    born("Rose",     "Aster",   F)
    born("Alice",    "William", M)
    born("Alice",    "Ron",     M)
    born("Alice",    "Ginny",   F)

    return ft
