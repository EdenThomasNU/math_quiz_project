"""
question.py

This module defines the Question class used in the quiz application.
"""


class Question:
    """
    Represents a single quiz question.

    Attributes:
        text (str): The question text.
        answer (int): The correct answer.
    """

    def __init__(self, text, answer):
        """
        Initializes a new question.

        Args:
            text (str): The question text.
            answer (int): The correct answer.
        """
        self.text = text
        self.answer = answer

    def check_answer(self, user_answer):
        """
        Checks if the user's answer is correct.

        Args:
            user_answer (str): The user's input answer.

        Returns:
            bool: True if correct, False otherwise.
        """
        try:
            return int(user_answer) == self.answer
        except ValueError:
            return False