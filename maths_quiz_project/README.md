# Math Quiz Project

## Introduction


This project is a Mathematics Quiz Application designed to help the user persona which is children visting my company. The application provides an interactive graphical user interface (GUI) that allows users to answer randomly generated math questions. The system evaluates responses, provides immediate feedback, and stores results in a persistent data format for later analysis.

The Minimum Viable Product (MVP) focuses on addition questions, providing a simple but effective way to test and reinforce numerical reasoning. The application allows users to generate new questions, submit answers, view their score, and automatically store results in a CSV file.

My company champions continuous learning, so providing this to children who are inspired by my company to challenge their congnative ability would push forward this mission. The application demonstrates key software engineering principles, including object-oriented programming, data persistence, exception handling, input validation, GUI design, and automated testing.

The system was developed using Python and the Tkinter library for the graphical interface. It follows a structured software development lifecycle including planning, design, implementation, testing, and evaluation. The project is stored in a GitHub repository to support version control, documentation, and professional software development practices.

## Design Section

### GUI Design

The graphical user interface was designed to be simple, intuitive, and accessible for beginner users. The interface includes the following components:

• Application title
• Question display label
• Answer input field
• Submit answer button
• New question button
• Result feedback label
• Score display

![alt text](image.png)

https://www.figma.com/design/G5KTYXDXy00SUp2jjqtCnX/Untitled?node-id=0-1&p=f&t=ztcLrBF5mLUdIEH3-0

1. The user journey follows these steps:
2. User launches the application
3. User clicks "New Question"
4. A random math question appears
5. User enters an answer
6.  User clicks "Submit Answer"
7. System validates input
8. System displays correct or incorrect result
9. System updates score
10. System saves result to CSV file


This design ensures clarity and usability while minimising user confusion.

Functional Requirements

Functional requirements define what the system must do.

### Functional requirements (FR):

FR1	The system must display math questions

FR2	The system must accept user input

FR3	The system must validate user input

FR4	The system must check answer 

FR5	The system must display feedback

FR6	The system must store results in CSV file

FR7	The system must update score

FR8	The system must generate random questions


### Non-Functional Requirements:

Non-functional requirements define system quality.

Requirement	Description:

1. Interface must be useable

2. System must be reliable and not crash on invalid input

3. System must respond instantly for high performance

4. Code must be readable and documented for maintainability

5. System should allow scability

### Tech Stack


1. Python	Programming language

2. Tkinter	GUI framework
 
3. CSV	Data storage format

4. GitHub	Version control

5. Pytest	Unit testing framework


Tkinter was selected because it is built into Python and does not require external installation.

### Code Design

The system follows an object-oriented design using two main classes:

#### Question Class

Represents a single question.

Attributes:

• question text
• correct answer

Methods:

• check_answer()

Purpose:

Receives question data and checks answer using logic.

#### Quiz Class

Manages quiz state and score.

Attributes:

• score
• current question

Methods:

• generate_question()
• check_answer()

Purpose:

Controls quiz flow and manages score tracking.


### Module Design

The application is divided into modules:

1. main.py for GUI 
2. quiz.py for quiz logic
3. question.py for question class
4. validation.py for input validation
5. storage.py for CSV data storage
6. tests folder and test_validation.py for unit tests

This modular structure improves maintainability and readability.

## Development Section


### Question Class Implementation:

The Question class stores question text and answer.

Example:

class Question:

    def __init__(self, text, answer):
        self.text = text
        self.answer = answer

    def check_answer(self, user_answer):
        return int(user_answer) == self.answer

This class demonstrates object-oriented programming principles, including encapsulation.

### Quiz Class Implementation:

The Quiz class generates questions and tracks score.

Example:

def generate_question(self):

    num1 = random.randint(1, 20)
    num2 = random.randint(1, 20)

    answer = num1 + num2

    question_text = f"What is {num1} + {num2}?"

    self.current_question = Question(question_text, answer)

    return self.current_question

This function generates random questions.

### Input Validation Implementation:

Input validation ensures system reliability.

Example:

def validate_number(input_value):

    try:
        int(input_value)
        return True

    except ValueError:
        return False

This function is a pure function because it always produces the same output for the same input.

### CSV Storage:

CSV storage allows persistent data saving.

Example:

def save_result(question, user_answer, correct_answer, result):

    with open("results.csv", "a") as file:

        writer = csv.writer(file)

        writer.writerow([question, user_answer, correct_answer, result])

This allows result tracking for analysis.

### GUI Implementation:

Tkinter was used to create the GUI.

Example:

window = tk.Tk()

window.title("Math Quiz Application")

Buttons and labels provide user interaction.

The GUI interacts with quiz logic and storage modules.

### Exception Handling:

Exception handling prevents crashes.

Example:

try:
    int(input_value)

except ValueError:
    return False

This ensures safe input handling.

### Testing Section:

Testing ensures software reliability.

Two testing methods were used:

1. Manual testing
2. Automated unit testing

Manual testing verifies real user interaction.

Unit testing verifies individual functions.

Manual testing confirmed correct functionality.

Unit testing was performed using pytest.

Example:

def test_valid_number():

    assert validate_number("10") == True

Results:

All tests passed successfully.

Unit testing ensures reliable validation logic.

## Documentation Section
### User Documentation

Steps to run the application:

1. Install Python 3.9+

2. Open project folder

3. Run: python main.py

4. Click "New Question"

5. Enter answer

6. Click "Submit Answer"

7. View result and score

Results are saved automatically.

### Technical Documentation

Project structure:

math_quiz_app/
main.py
quiz.py
question.py
validation.py
storage.py
results.csv
tests/
    tests_validation.py

Main components:


question. py stores question data 
quiz.py controls quiz logic
validation.py validates user input
storage.py saves CSV data
main.py provides the GUI interface

Code uses modular design for maintainability.

## Evaluation Section

One major success was the implementation of a functional GUI using Tkinter. The interface is clear, easy to use, and responsive. Users can generate questions, submit answers, and receive immediate feedback. This significantly improves usability compared to a command-line application.

Another success was the use of object-oriented programming. The Question and Quiz classes improved code organisation, readability, and scalability. Encapsulation allowed question logic to remain separate from GUI logic, improving maintainability.

Persistent data storage using CSV was also successfully implemented. This ensures that quiz results are saved permanently, allowing analysis of performance over time.

The use of input validation and exception handling significantly improved system reliability. Invalid inputs do not crash the system, and users receive clear error messages.

Unit testing and manual testing ensured that all functions operate correctly. The validation function was tested using automated unit tests, ensuring consistent behaviour.

The modular code structure improved maintainability and readability. Each module has a clear responsibility, following software engineering best practices.

However, there are areas for improvement.

The current system only supports addition questions. Future versions could include subtraction, multiplication, and division.

The GUI design could be improved with better styling and layout.

The system could include user profiles and advanced score tracking.

The system could also include graphical performance statistics.

Despite these limitations, the project successfully demonstrates key programming concepts, including GUI development, object-oriented programming, data storage, testing, validation, and documentation.


## Conclusion

The math quiz app successfully demonstrates the design, development, testing, and documentation of a software solution. The system provides an effective tool for numerical skill assessment which will be used to champion continuous skill development in my company, while demonstrating key software engineering principles.


### GitHub Repository

GitHub repository link:

(Add your GitHub link here)

# End of README