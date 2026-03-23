"""
Entry point for the Glynac Family Tree application.

Usage:
    python main.py <path-to-input-file>

Example:
    python main.py data/sample_input.txt
"""

import sys
from src.seeder import build_arthur_family
from src.command_processor import CommandProcessor


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage:   python main.py <path-to-input-file>")
        print("Example: python main.py data/sample_input.txt")
        sys.exit(1)

    filepath = sys.argv[1]
    family_tree = build_arthur_family()
    processor = CommandProcessor(family_tree)
    processor.process_file(filepath)


if __name__ == "__main__":
    main()
