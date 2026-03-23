# King Arthur Family Tree

A Python solution to the **Glynac Data Engineer Coding Challenge**.

Models the family tree of King Arthur of Lengaburu, supporting two commands:
- `ADD_CHILD` — add a child to any family through the mother
- `GET_RELATIONSHIP` — find all people related to someone by a given relationship

---

## Requirements

- Python 3.10+
- pytest (for running tests)

---

## Setup

```bash
# Clone / unzip the project, then:
pip install -r requirements.txt
```

---

## Running the Application

```bash
python main.py <path-to-input-file>

# Example using the provided sample:
python main.py data/sample_input.txt
```

**Input file format:**
```
ADD_CHILD  <Mother's-Name>  <Child's-Name>  <Gender>
GET_RELATIONSHIP  <Name>  <Relationship>
```
Lines beginning with `#` are treated as comments. Blank lines are ignored.

**Example input:**
```
ADD_CHILD Flora Minerva Female
GET_RELATIONSHIP Remus Maternal-Aunt
GET_RELATIONSHIP Minerva Siblings
```

**Expected output:**
```
CHILD_ADDED
Dominique Minerva
Victoire Ted Dominique Louis
```

---

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run a specific test file
pytest tests/test_relationships.py -v
```

---

## Supported Relationships

| Relationship     | Definition                                    |
|------------------|-----------------------------------------------|
| `Siblings`       | All people sharing the same mother            |
| `Son`            | Male children                                 |
| `Daughter`       | Female children                               |
| `Maternal-Aunt`  | Mother's sisters                              |
| `Maternal-Uncle` | Mother's brothers                             |
| `Paternal-Aunt`  | Father's sisters                              |
| `Paternal-Uncle` | Father's brothers                             |
| `Sister-In-Law`  | Spouse's sisters + wives of male siblings     |
| `Brother-In-Law` | Spouse's brothers + husbands of female sibs   |

---

## Return Values

| Value                  | Meaning                                          |
|------------------------|--------------------------------------------------|
| `CHILD_ADDED`          | Child successfully added                         |
| `CHILD_ADDITION_FAILED`| Named person is male, or child name already used |
| `PERSON_NOT_FOUND`     | Named person does not exist in the tree          |
| `RELATIONSHIP_NOT_FOUND` | Relationship type is not supported             |
| `NONE`                 | No relatives found for this relationship         |
| Space-separated names  | Relatives listed in insertion order              |

---

## Project Structure

```
family_tree/
├── src/
│   ├── gender.py            # Gender enum (Male / Female)
│   ├── person.py            # Person model (core data structure)
│   ├── relationships.py     # Relationship resolver — Strategy Pattern
│   ├── family_tree.py       # FamilyTree — manages members & commands
│   ├── seeder.py            # Pre-seeds the Arthur family tree
│   └── command_processor.py # Reads & dispatches commands from a file
├── tests/
│   ├── test_person.py       # Unit tests for Person model
│   ├── test_add_child.py    # Tests for ADD_CHILD command
│   ├── test_relationships.py# Tests for all relationship types
│   └── test_command_processor.py  # Integration tests (file → stdout)
├── data/
│   └── sample_input.txt     # Sample input matching the challenge examples
├── main.py                  # Entry point
├── requirements.txt
└── README.md
```

---

## Design Decisions

### OOP Model
- **`Person`** — holds name, gender, spouse, parents, and children.
  Children are stored as a list to preserve insertion order (required by the spec).
- **`FamilyTree`** — owns a name→Person registry (O(1) lookup), exposes
  `add_child` and `get_relationship` as the public API.
- **`CommandProcessor`** — single responsibility: parse input → call FamilyTree → print output.

### Strategy Pattern for Relationships
`relationships.py` contains one function per relationship type. All functions
are registered in a single `RELATIONSHIP_HANDLERS` dictionary.

**Adding a new relationship requires only:**
1. Write a new function.
2. Add one entry to `RELATIONSHIP_HANDLERS`.

No changes to `FamilyTree`, `CommandProcessor`, or any other module are needed
(**Open/Closed Principle**).

### Seeder vs. Public API
The seeder uses an internal `born()` helper that bypasses `add_child`'s
public validation (e.g. "mother not found"). This keeps the public API strict
while still allowing initial family construction. The public `add_child` is
only used for commands coming from the input file.

---

## Assumptions

1. **Children are always added through the mother.** The father is inferred
   from the mother's current spouse at the time of birth.
2. **Darcy and Alice are not biological children of Ginerva + Harry.**
   They are spouses who married into the family (James married Darcy, Albus
   married Alice). This is confirmed by the challenge sample:
   `GET_RELATIONSHIP Lily Sister-In-Law → Darcy Alice`.
3. **Victoire's spouse is unnamed.** Remus is added through Victoire as mother;
   his `father` reference is `None`.
4. **Charlie has no spouse or children** as shown in the diagram.
5. **`Siblings` returns all siblings regardless of gender**, in insertion order.
   The challenge sample showing "Victoire Dominique Louis" for Minerva's
   siblings appears to omit Ted; this implementation includes all siblings
   as the definition implies.

---

## Out of Scope

As stated in the challenge: persistence, authentication, logging,
concurrency, and monitoring are deliberately excluded.
