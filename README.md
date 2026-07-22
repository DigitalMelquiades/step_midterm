# Midterm Project's summary

## 1. Calculator (`calculator.py`)
* This application allows users to perform basic arithmetic operations (+, -, *, /) along with power and square root calculations. 
* It includes robust input validation to gracefully handle incorrect inputs or invalid mathematical operations, such as dividing by zero or finding the square root of a negative number.

## 2. Guess the Number Game (`number_guesser.py`)
* In this game, the program generates a random number within a user-specified minimum and maximum interval. 
* Users are asked to guess the number and receive hints indicating whether their guess is too high or too low]. 
* The game actively tracks and displays the total number of attempts it takes for the user to guess correctly.

## 3. Hangman (`hangman.py`)
* This word-guessing game selects a random word from a predefined list and hides it using underscores. 
* It features four distinct difficulty levels (Easy, Medium, Hard, Hardcore) that dictate the number of allowed failed attempts.
* The program continuously checks if the user's guessed letter exists in the hidden word and reveals it accordingly until the word is completed or attempts run out.

## 4. Translator (`translator.py`)
* A dictionary application that allows users to select translation pairs between English, Georgian, and Spanish. 
* The program reads existing translations from an external text file (`additional_files/dictionary.txt`). 
* If a searched word is not found, the application intelligently prompts the user to add the new word and its translations directly into the text file database.

## 5. ATM Simulator (`atm.py`)
* This application simulates basic ATM operations, allowing logged-in users to check their balance, deposit money, and withdraw funds. 
* To maintain persistent user account data and balances, the application reads from and writes to a text file (`additional_files/accounts.txt`).

## 6. Book Management System (`book_manager.py`)
* An Object-Oriented Programming (OOP) application that allows users to manage a list of books. 
* It utilizes a `Book` class—which inherits from a base `LibraryItem` class—to store attributes like title, author, and publication year. 
* A `BookManager` class handles the logic for adding new books, viewing the entire catalog, and searching for specific titles
## 7. Student Management System (`student_manager.py`)
* An OOP-based system designed to manage student records. 
* It features a `Student` class (inheriting from a base `Person` class) that encapsulates attributes such as name, roll number, and grade. 
* The integrated `StudentManager` class provides a menu-driven interface to add students, view records, search by roll number, and dynamically update a student's grade.

---

## ✅ Technical Requirements Met

This project successfully fulfills the following criteria outlined in the course documentation:
* **Core Logic:** The project actively uses different types of variables, conditional operators, and loop structures.
* **Data Structures:** The project successfully utilizes arrays (Python lists) and dictionaries to store and manipulate data.
* **Functions:** Custom user-defined functions are implemented across all modules to keep the code modular and clean.
* **File Handling:** The project demonstrates the ability to create, read, and edit text files (as seen in the ATM and Translator apps).
* **OOP Principles:** The Book and Student management systems heavily showcase Object-Oriented Programming concepts, including inheritance, encapsulation, and polymorphism.
* **Documentation:** All modules are thoroughly commented to explain logic and flow.
* **References** Code is woven with references, like they were written in cipher-text, Sanskrit manuscript 

## 🚀 How to Run
1. Ensure you have Python 3.x installed on your machine.
2. Clone this repository to your local environment.
3. Navigate to the project directory.
4. Run any of the Python files directly via your terminal. For example:
   ```bash
   python atm.py
