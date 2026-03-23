"""
Integration tests for CommandProcessor.

These tests write commands to a temporary file and verify the printed output,
closely mirroring how the application is used end-to-end.
"""

import os
import tempfile
from io import StringIO
from unittest.mock import patch

import pytest

from src.seeder import build_arthur_family
from src.command_processor import CommandProcessor


@pytest.fixture
def processor():
    return CommandProcessor(build_arthur_family())


def run(processor: CommandProcessor, commands: str) -> list[str]:
    """
    Write commands to a temp file, run the processor, and return printed lines.
    """
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write(commands)
        filepath = f.name

    printed: list[str] = []
    try:
        with patch("builtins.print", side_effect=lambda s: printed.append(s)):
            processor.process_file(filepath)
    finally:
        os.unlink(filepath)

    return printed


# ── Challenge sample scenarios ────────────────────────────────────────────────

class TestChallengeSamples:

    def test_sample_main_scenario(self, processor):
        """Replicates the primary sample from the challenge (page 9)."""
        output = run(
            processor,
            "ADD_CHILD Flora Minerva Female\n"
            "GET_RELATIONSHIP Remus Maternal-Aunt\n"
            "GET_RELATIONSHIP Minerva Siblings\n",
        )
        assert output[0] == "CHILD_ADDED"
        assert set(output[1].split()) == {"Dominique", "Minerva"}
        # All of Flora's other children are Minerva's siblings
        assert set(output[2].split()) == {"Victoire", "Ted", "Dominique", "Louis"}

    def test_sample_1_person_not_found(self, processor):
        """Sample 1: Luna doesn't exist → PERSON_NOT_FOUND for both commands."""
        output = run(
            processor,
            "ADD_CHILD Luna Lola Female\n"
            "GET_RELATIONSHIP Luna Maternal-Aunt\n",
        )
        assert output[0] == "PERSON_NOT_FOUND"
        assert output[1] == "PERSON_NOT_FOUND"

    def test_sample_2_child_addition_failed(self, processor):
        """Sample 2: Ted is male → CHILD_ADDITION_FAILED."""
        output = run(
            processor,
            "ADD_CHILD Ted Bella Female\n"
            "GET_RELATIONSHIP Remus Siblings\n",
        )
        assert output[0] == "CHILD_ADDITION_FAILED"
        assert output[1] == "NONE"

    def test_sample_3_sister_in_law(self, processor):
        """Sample 3: Lily's sisters-in-law are Darcy and Alice."""
        output = run(processor, "GET_RELATIONSHIP Lily Sister-In-Law\n")
        assert set(output[0].split()) == {"Darcy", "Alice"}


# ── File handling ─────────────────────────────────────────────────────────────

class TestFileHandling:

    def test_comments_skipped(self, processor):
        output = run(processor, "# This is a comment\nGET_RELATIONSHIP Bill Siblings\n")
        assert len(output) == 1

    def test_blank_lines_skipped(self, processor):
        output = run(processor, "\n\nGET_RELATIONSHIP Bill Siblings\n\n")
        assert len(output) == 1

    def test_file_not_found_prints_error(self, processor, capsys):
        processor.process_file("/no/such/file.txt")
        captured = capsys.readouterr()
        assert "ERROR" in captured.out

    def test_multiple_commands_processed_in_order(self, processor):
        output = run(
            processor,
            "GET_RELATIONSHIP Ronald Son\n"
            "GET_RELATIONSHIP Ronald Daughter\n",
        )
        assert output[0] == "Hugo"
        assert output[1] == "Rose"


# ── Input validation ──────────────────────────────────────────────────────────

class TestInputValidation:

    def test_invalid_gender_returns_error(self, processor):
        output = run(processor, "ADD_CHILD Flora NewChild Unknown\n")
        assert "ERROR" in output[0]

    def test_unknown_command_returns_error(self, processor):
        output = run(processor, "REMOVE_CHILD Flora Victoire\n")
        assert "ERROR" in output[0]

    def test_add_child_too_few_args_returns_error(self, processor):
        output = run(processor, "ADD_CHILD Flora\n")
        assert "ERROR" in output[0]

    def test_get_relationship_too_few_args_returns_error(self, processor):
        output = run(processor, "GET_RELATIONSHIP Lily\n")
        assert "ERROR" in output[0]
