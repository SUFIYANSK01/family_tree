from __future__ import annotations
from typing import Optional
from .family_tree import FamilyTree
from .gender import Gender


class CommandProcessor:
    """
    Reads a text file of commands and executes them against the family tree,
    printing results to stdout.

    Supported commands:
        ADD_CHILD  <Mother's-Name>  <Child's-Name>  <Gender>
        GET_RELATIONSHIP  <Name>  <Relationship>

    Lines beginning with '#' are treated as comments and ignored.
    Blank lines are also skipped.
    """

    def __init__(self, family_tree: FamilyTree) -> None:
        self.family_tree = family_tree

    # ── Public interface ──────────────────────────────────────────────────────

    def process_file(self, filepath: str) -> None:
        """Read commands from filepath and print each result to stdout."""
        try:
            with open(filepath, "r") as f:
                for line_num, raw_line in enumerate(f, start=1):
                    line = raw_line.strip()
                    if not line or line.startswith("#"):
                        continue
                    result = self._process_line(line, line_num)
                    if result is not None:
                        print(result)
        except FileNotFoundError:
            print(f"ERROR: Input file not found: '{filepath}'")
        except IOError as exc:
            print(f"ERROR: Could not read file '{filepath}': {exc}")

    # ── Private helpers ───────────────────────────────────────────────────────

    def _process_line(self, line: str, line_num: int) -> Optional[str]:
        """Parse and dispatch a single non-empty, non-comment line."""
        parts = line.split()
        command = parts[0].upper()

        if command == "ADD_CHILD":
            return self._handle_add_child(parts, line_num)
        elif command == "GET_RELATIONSHIP":
            return self._handle_get_relationship(parts, line_num)
        else:
            return f"ERROR: Unknown command '{parts[0]}' on line {line_num}"

    def _handle_add_child(self, parts: list, line_num: int) -> str:
        if len(parts) != 4:
            return (
                f"ERROR: ADD_CHILD expects 3 arguments "
                f"(Mother Child Gender) on line {line_num}, "
                f"got {len(parts) - 1}."
            )

        _, mother_name, child_name, gender_str = parts

        try:
            gender = Gender.from_string(gender_str)
        except ValueError:
            return (
                f"ERROR: Invalid gender '{gender_str}' on line {line_num}. "
                f"Expected 'Male' or 'Female'."
            )

        return self.family_tree.add_child(mother_name, child_name, gender)

    def _handle_get_relationship(self, parts: list, line_num: int) -> str:
        if len(parts) != 3:
            return (
                f"ERROR: GET_RELATIONSHIP expects 2 arguments "
                f"(Name Relationship) on line {line_num}, "
                f"got {len(parts) - 1}."
            )

        _, name, relationship = parts
        return self.family_tree.get_relationship(name, relationship)
