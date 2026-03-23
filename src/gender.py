from enum import Enum


class Gender(Enum):
    MALE = "Male"
    FEMALE = "Female"

    @classmethod
    def from_string(cls, value: str) -> "Gender":
        """Parse a Gender from a string (case-insensitive)."""
        mapping = {
            "male": cls.MALE,
            "female": cls.FEMALE,
        }
        result = mapping.get(value.lower())
        if result is None:
            raise ValueError(
                f"Invalid gender: '{value}'. Expected 'Male' or 'Female'."
            )
        return result
