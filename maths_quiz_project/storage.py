"""
storage.py

Handles saving and loading quiz results using CSV files.
"""

import csv
import os

FILE_NAME = "results.csv"


def create_file_if_not_exists():
    """
    Creates the CSV file if it doesn't exist.
    """
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Question", "User Answer", "Correct Answer", "Result"])


def save_result(question, user_answer, correct_answer, result):
    """
    Saves a quiz result to CSV file.

    Args:
        question (str): Question text
        user_answer (str): User input
        correct_answer (int): Correct answer
        result (str): Correct or Incorrect
    """
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([question, user_answer, correct_answer, result])


def load_results():
    """
    Loads all results from CSV.

    Returns:
        list: List of rows
    """
    results = []

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                results.append(row)
    except FileNotFoundError:
        pass

    return results