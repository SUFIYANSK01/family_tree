"""
Tests for GET_RELATIONSHIP covering all supported relationship types.

Sample scenarios from the challenge document are tested explicitly.
"""

import pytest
from src.seeder import build_arthur_family
from src.gender import Gender


def names(result: str) -> set:
    """Helper: split a result string into a set of names."""
    if result in ("NONE", "PERSON_NOT_FOUND", "RELATIONSHIP_NOT_FOUND"):
        return {result}
    return set(result.split())


class TestSiblings:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_bill_siblings(self):
        assert names(self.ft.get_relationship("Bill", "Siblings")) == {
            "Charlie", "Percy", "Ronald", "Ginerva"
        }

    def test_remus_no_siblings(self):
        assert self.ft.get_relationship("Remus", "Siblings") == "NONE"

    def test_rose_siblings(self):
        assert names(self.ft.get_relationship("Rose", "Siblings")) == {"Hugo"}

    def test_lily_siblings(self):
        assert names(self.ft.get_relationship("Lily", "Siblings")) == {"James", "Albus"}

    def test_siblings_include_all_genders(self):
        # Flora's children: Victoire(F), Ted(M), Dominique(F), Louis(M)
        # Victoire's siblings should include Ted (male)
        result = names(self.ft.get_relationship("Victoire", "Siblings"))
        assert "Ted" in result


class TestSonDaughter:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_ronald_son(self):
        assert self.ft.get_relationship("Ronald", "Son") == "Hugo"

    def test_ronald_daughter(self):
        assert self.ft.get_relationship("Ronald", "Daughter") == "Rose"

    def test_margaret_sons(self):
        assert names(self.ft.get_relationship("Margaret", "Son")) == {
            "Bill", "Charlie", "Percy", "Ronald"
        }

    def test_margaret_daughter(self):
        assert self.ft.get_relationship("Margaret", "Daughter") == "Ginerva"

    def test_percy_no_sons(self):
        assert self.ft.get_relationship("Percy", "Son") == "NONE"

    def test_alice_daughters(self):
        assert self.ft.get_relationship("Alice", "Daughter") == "Ginny"

    def test_alice_sons(self):
        assert names(self.ft.get_relationship("Alice", "Son")) == {"William", "Ron"}


class TestMaternalAunt:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_remus_maternal_aunt(self):
        # Victoire's female siblings: Dominique
        assert self.ft.get_relationship("Remus", "Maternal-Aunt") == "Dominique"

    def test_remus_maternal_aunt_after_adding_minerva(self):
        # After adding Minerva (F) to Flora, she becomes another maternal aunt
        self.ft.add_child("Flora", "Minerva", Gender.FEMALE)
        result = names(self.ft.get_relationship("Remus", "Maternal-Aunt"))
        assert result == {"Dominique", "Minerva"}

    def test_hugo_maternal_aunt(self):
        # Helen is external with no siblings in tree
        assert self.ft.get_relationship("Hugo", "Maternal-Aunt") == "NONE"

    def test_hugo_maternal_aunt_is_none(self):
        assert self.ft.get_relationship("Hugo", "Maternal-Aunt") == "NONE"


class TestMaternalUncle:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_remus_maternal_uncle(self):
        # Victoire's male siblings: Ted, Louis
        assert names(self.ft.get_relationship("Remus", "Maternal-Uncle")) == {"Ted", "Louis"}

    def test_draco_maternal_uncle(self):
        # Rose's male siblings: Hugo
        assert self.ft.get_relationship("Draco", "Maternal-Uncle") == "Hugo"

    def test_hugo_maternal_uncle(self):
        # Helen (external) has no siblings in tree
        assert self.ft.get_relationship("Hugo", "Maternal-Uncle") == "NONE"

    def test_ginny_maternal_uncle(self):
        # Alice is external (no siblings in tree)
        assert self.ft.get_relationship("Ginny", "Maternal-Uncle") == "NONE"


class TestPaternalAunt:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_hugo_paternal_aunt(self):
        # Ronald's female siblings: Ginerva
        assert self.ft.get_relationship("Hugo", "Paternal-Aunt") == "Ginerva"

    def test_remus_paternal_aunt(self):
        # Victoire's spouse (Remus's father) is not in the tree
        assert self.ft.get_relationship("Remus", "Paternal-Aunt") == "NONE"

    def test_draco_paternal_aunt(self):
        # Malfoy (external) has no siblings in tree
        assert self.ft.get_relationship("Draco", "Paternal-Aunt") == "NONE"


class TestPaternalUncle:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_hugo_paternal_uncle(self):
        # Ronald's male siblings: Bill, Charlie, Percy
        assert names(self.ft.get_relationship("Hugo", "Paternal-Uncle")) == {
            "Bill", "Charlie", "Percy"
        }

    def test_molly_paternal_uncle(self):
        # Percy's male siblings: Bill, Charlie, Ronald
        assert names(self.ft.get_relationship("Molly", "Paternal-Uncle")) == {
            "Bill", "Charlie", "Ronald"
        }

    def test_draco_paternal_uncle(self):
        # Malfoy (external) has no siblings
        assert self.ft.get_relationship("Draco", "Paternal-Uncle") == "NONE"


class TestSisterInLaw:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_lily_sister_in_law(self):
        # Lily's male siblings: James (wife=Darcy), Albus (wife=Alice)
        # Matches the challenge sample output exactly
        assert names(self.ft.get_relationship("Lily", "Sister-In-Law")) == {"Darcy", "Alice"}

    def test_lily_sister_in_law_order(self):
        # Order should be Darcy first (James added before Albus)
        result = self.ft.get_relationship("Lily", "Sister-In-Law")
        parts = result.split()
        assert parts == ["Darcy", "Alice"]

    def test_ronald_sister_in_law(self):
        # Ronald's male siblings: Bill (wife=Flora), Percy (wife=Audrey)
        # Ronald's spouse Helen has no sisters in tree
        assert names(self.ft.get_relationship("Ronald", "Sister-In-Law")) == {"Flora", "Audrey"}

    def test_charlie_no_sister_in_law(self):
        # Charlie has no spouse and his brothers' wives are sisters-in-law to him
        # Charlie's male siblings: Bill (wife=Flora), Percy (wife=Audrey), Ronald (wife=Helen)
        assert names(self.ft.get_relationship("Charlie", "Sister-In-Law")) == {
            "Flora", "Audrey", "Helen"
        }


class TestBrotherInLaw:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_ginerva_brother_in_law(self):
        # Harry (external) has no siblings in tree
        # Ginerva's female siblings: none (all siblings are male)
        assert self.ft.get_relationship("Ginerva", "Brother-In-Law") == "NONE"

    def test_lily_brother_in_law(self):
        # Lily has no spouse, no female siblings
        assert self.ft.get_relationship("Lily", "Brother-In-Law") == "NONE"

    def test_rose_brother_in_law(self):
        # Rose's spouse Malfoy has no siblings in tree
        # Rose's male siblings: Hugo (no spouse)
        assert self.ft.get_relationship("Rose", "Brother-In-Law") == "NONE"

    def test_flora_brother_in_law(self):
        # Flora's spouse = Bill; Bill's male siblings: Charlie, Percy, Ronald
        assert names(self.ft.get_relationship("Flora", "Brother-In-Law")) == {
            "Charlie", "Percy", "Ronald"
        }


class TestErrorCases:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_person_not_found(self):
        assert self.ft.get_relationship("Luna", "Maternal-Aunt") == "PERSON_NOT_FOUND"

    def test_unknown_relationship(self):
        assert self.ft.get_relationship("Bill", "Cousin") == "RELATIONSHIP_NOT_FOUND"

    def test_empty_string_name(self):
        assert self.ft.get_relationship("", "Siblings") == "PERSON_NOT_FOUND"
