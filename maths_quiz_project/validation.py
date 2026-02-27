"""
validation.py

Contains input validation functions.
These are pure functions.
"""


def validate_number(input_value):
    """
    Validates if input is a valid integer.

    Pure function: always returns same output for same input.

    Args:
        input_value (str): User input.

    Returns:
        bool: True if valid integer, False otherwise.
    """
    try:
        int(input_value)
        return True
    except ValueError:
        return False