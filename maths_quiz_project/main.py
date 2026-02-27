"""
main.py

Main GUI application using Tkinter.
"""

import tkinter as tk
from tkinter import messagebox

from quiz import Quiz
from validation import validate_number
from storage import save_result, create_file_if_not_exists


# Initialize quiz
quiz = Quiz()

# Create CSV file
create_file_if_not_exists()


def new_question():
    """
    Displays a new question.
    """
    question = quiz.generate_question()

    question_label.config(text=question.text)

    answer_entry.delete(0, tk.END)

    result_label.config(text="")


def submit_answer():
    """
    Handles answer submission.
    """

    user_answer = answer_entry.get()

    # Validate input
    if not validate_number(user_answer):
        messagebox.showerror("Error", "Please enter a valid number.")
        return

    correct = quiz.check_answer(user_answer)

    question = quiz.current_question

    if correct:

        result_label.config(text="Correct!", fg="green")

        save_result(
            question.text,
            user_answer,
            question.answer,
            "Correct"
        )

    else:

        result_label.config(text="Incorrect!", fg="red")

        save_result(
            question.text,
            user_answer,
            question.answer,
            "Incorrect"
        )

    score_label.config(text=f"Score: {quiz.score}")


# Create window
window = tk.Tk()

window.title("Math Quiz Application")

window.geometry("400x300")


# GUI Elements

title_label = tk.Label(
    window,
    text="Math Quiz",
    font=("Arial", 18)
)

title_label.pack(pady=10)


question_label = tk.Label(
    window,
    text="Click New Question",
    font=("Arial", 14)
)

question_label.pack(pady=10)


answer_entry = tk.Entry(
    window,
    font=("Arial", 14)
)

answer_entry.pack(pady=10)


submit_button = tk.Button(
    window,
    text="Submit Answer",
    command=submit_answer
)

submit_button.pack(pady=5)


new_button = tk.Button(
    window,
    text="New Question",
    command=new_question
)

new_button.pack(pady=5)


result_label = tk.Label(
    window,
    text="",
    font=("Arial", 14)
)

result_label.pack(pady=10)


score_label = tk.Label(
    window,
    text="Score: 0",
    font=("Arial", 12)
)

score_label.pack(pady=10)


# Start GUI
window.mainloop()