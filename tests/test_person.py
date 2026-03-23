"""Unit tests for the Person model."""

import pytest
from src.person import Person
from src.gender import Gender


class TestPersonCreation:

    def test_create_male_person(self):
        p = Person("Arthur", Gender.MALE)
        assert p.name == "Arthur"
        assert p.is_male()
        assert not p.is_female()

    def test_create_female_person(self):
        p = Person("Margaret", Gender.FEMALE)
        assert p.name == "Margaret"
        assert p.is_female()
        assert not p.is_male()

    def test_initial_spouse_none(self):
        assert Person("Arthur", Gender.MALE).spouse is None

    def test_initial_parents_none(self):
        p = Person("Arthur", Gender.MALE)
        assert p.mother is None
        assert p.father is None

    def test_initial_children_empty(self):
        assert Person("Arthur", Gender.MALE).children == []

    def test_repr(self):
        p = Person("Arthur", Gender.MALE)
        assert "Arthur" in repr(p)


class TestSpouse:

    def test_set_spouse_bidirectional(self):
        arthur = Person("Arthur", Gender.MALE)
        margaret = Person("Margaret", Gender.FEMALE)
        arthur.set_spouse(margaret)
        assert arthur.spouse is margaret
        assert margaret.spouse is arthur


class TestAddChild:

    def setup_method(self):
        self.mother = Person("Flora", Gender.FEMALE)
        self.father = Person("Bill", Gender.MALE)
        self.mother.set_spouse(self.father)

    def test_child_in_mother_children(self):
        child = Person("Victoire", Gender.FEMALE)
        self.mother.add_child(child)
        assert child in self.mother.children

    def test_child_in_father_children(self):
        child = Person("Victoire", Gender.FEMALE)
        self.mother.add_child(child)
        assert child in self.father.children

    def test_child_mother_reference(self):
        child = Person("Victoire", Gender.FEMALE)
        self.mother.add_child(child)
        assert child.mother is self.mother

    def test_child_father_reference(self):
        child = Person("Victoire", Gender.FEMALE)
        self.mother.add_child(child)
        assert child.father is self.father

    def test_child_added_without_spouse(self):
        lone_mother = Person("Victoire", Gender.FEMALE)
        child = Person("Remus", Gender.MALE)
        lone_mother.add_child(child)
        assert child.mother is lone_mother
        assert child.father is None

    def test_child_not_duplicated(self):
        child = Person("Victoire", Gender.FEMALE)
        self.mother.add_child(child)
        self.mother.add_child(child)
        assert self.mother.children.count(child) == 1

    def test_multiple_children_ordered(self):
        names = ["Victoire", "Ted", "Dominique", "Louis"]
        for name in names:
            self.mother.add_child(Person(name, Gender.MALE))
        assert [c.name for c in self.mother.children] == names


class TestGetSiblings:

    def test_only_child_has_no_siblings(self):
        mother = Person("Flora", Gender.FEMALE)
        child = Person("Victoire", Gender.FEMALE)
        mother.add_child(child)
        assert child.get_siblings() == []

    def test_siblings_exclude_self(self):
        mother = Person("Flora", Gender.FEMALE)
        victoire = Person("Victoire", Gender.FEMALE)
        ted = Person("Ted", Gender.MALE)
        mother.add_child(victoire)
        mother.add_child(ted)
        siblings = victoire.get_siblings()
        assert ted in siblings
        assert victoire not in siblings

    def test_no_mother_returns_empty(self):
        assert Person("Arthur", Gender.MALE).get_siblings() == []

    def test_equality_by_name(self):
        p1 = Person("Arthur", Gender.MALE)
        p2 = Person("Arthur", Gender.MALE)
        assert p1 == p2

    def test_inequality(self):
        assert Person("Arthur", Gender.MALE) != Person("Margaret", Gender.FEMALE)
