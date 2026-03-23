"""Tests for the FamilyTree.add_child public API."""

import pytest
from src.seeder import build_arthur_family
from src.gender import Gender


class TestAddChildSuccess:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_returns_child_added(self):
        assert self.ft.add_child("Flora", "Minerva", Gender.FEMALE) == "CHILD_ADDED"

    def test_child_is_findable(self):
        self.ft.add_child("Flora", "Minerva", Gender.FEMALE)
        assert self.ft.find("Minerva") is not None

    def test_child_gender_female(self):
        self.ft.add_child("Flora", "Minerva", Gender.FEMALE)
        assert self.ft.find("Minerva").is_female()

    def test_child_gender_male(self):
        self.ft.add_child("Flora", "NewSon", Gender.MALE)
        assert self.ft.find("NewSon").is_male()

    def test_child_mother_reference(self):
        self.ft.add_child("Flora", "Minerva", Gender.FEMALE)
        assert self.ft.find("Minerva").mother.name == "Flora"

    def test_child_father_reference(self):
        self.ft.add_child("Flora", "Minerva", Gender.FEMALE)
        assert self.ft.find("Minerva").father.name == "Bill"

    def test_child_appears_in_mothers_children(self):
        self.ft.add_child("Flora", "Minerva", Gender.FEMALE)
        flora = self.ft.find("Flora")
        assert any(c.name == "Minerva" for c in flora.children)

    def test_child_appears_in_fathers_children(self):
        self.ft.add_child("Flora", "Minerva", Gender.FEMALE)
        bill = self.ft.find("Bill")
        assert any(c.name == "Minerva" for c in bill.children)

    def test_add_to_mother_with_no_spouse(self):
        # Victoire has no named spouse in the tree
        result = self.ft.add_child("Victoire", "NewChild", Gender.FEMALE)
        assert result == "CHILD_ADDED"
        child = self.ft.find("NewChild")
        assert child.mother.name == "Victoire"
        assert child.father is None

    def test_new_child_has_correct_siblings(self):
        self.ft.add_child("Flora", "Minerva", Gender.FEMALE)
        minerva = self.ft.find("Minerva")
        sibling_names = {s.name for s in minerva.get_siblings()}
        assert sibling_names == {"Victoire", "Ted", "Dominique", "Louis"}


class TestAddChildErrors:

    def setup_method(self):
        self.ft = build_arthur_family()

    def test_mother_not_found(self):
        assert self.ft.add_child("Luna", "Lola", Gender.FEMALE) == "PERSON_NOT_FOUND"

    def test_add_to_male_fails(self):
        assert self.ft.add_child("Ted", "Bella", Gender.FEMALE) == "CHILD_ADDITION_FAILED"

    def test_add_to_king_arthur_fails(self):
        assert self.ft.add_child("Arthur", "NewChild", Gender.MALE) == "CHILD_ADDITION_FAILED"

    def test_add_to_ronald_fails(self):
        assert self.ft.add_child("Ronald", "NewChild", Gender.MALE) == "CHILD_ADDITION_FAILED"

    def test_duplicate_name_fails(self):
        # "Ted" already exists in the tree
        assert self.ft.add_child("Flora", "Ted", Gender.MALE) == "CHILD_ADDITION_FAILED"

    def test_not_found_does_not_create_person(self):
        self.ft.add_child("Luna", "Lola", Gender.FEMALE)
        assert self.ft.find("Lola") is None
