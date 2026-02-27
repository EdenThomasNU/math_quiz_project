"""
quiz.py

Defines Quiz class
"""

from question import Question
import random


class Quiz:
    """
    Manages quiz questions and score.
    """

    def __init__(self):
        """
        Starts quiz with questions and score.
        """
        self.score = 0
        self.current_question = None

    def generate_question(self):
        """
        Generates random math question.

        Returns:
            Question: New Question object
        """
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)

        answer = num1 + num2

        question_text = f"What is {num1} + {num2}?"

        self.current_question = Question(question_text, answer)

        return self.current_question

    def check_answer(self, user_answer):
        """
        Checks answer and updates score.

        """
        if self.current_question.check_answer(user_answer):
            self.score += 1
            return True

        return False