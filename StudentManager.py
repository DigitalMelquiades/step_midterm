class Person:
    """ Base class representing anyone with a name """

    def __init__(self, name: str) -> None:
        self.name = name

    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name must be a non-empty string.")
        self._name = value.strip()

    def display_info(self) -> None:
        print(f"Name: {self._name}")

class Student(Person):
    """ A Student is-a Person that also has a roll number and a grade """

    VALID_GRADES = ('A','B','C','D','F')

    def __init__(self, name: str, roll_number: int, grade: str) -> None:
        super().__init__(name)
        self.roll_number = roll_number
        self.grade = grade

    @property
    def roll_number(self) -> int:
        return self._roll_number
    @roll_number.setter
    def roll_number(self, value: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Roll number must be an integer")
        if value <= 0:
            raise ValueError("Roll number must be a positive integer")
        self._roll_number = value

    @property
    def grade(self) -> str:
        return self._grade
    @grade.setter
    def grade(self, value: str) -> None:
        if not isinstance(value, str) or len(value.strip()) != 1:
            raise ValueError("Grade must be a single character")
        normalized = value.strip().upper()
        if normalized not in Student.VALID_GRADES:
            raise ValueError(f"Grade must be one of {Student.VALID_GRADES}")
        self._grade = normalized

    def display_info(self) -> None:
        """ Overrides Person.display_info(). Hence, using Polymorphism """
        print('='*8)
        super().display_info()
        print(f"Roll Number: {self._roll_number}")
        print(f"Grade: {self._grade}")
        print('='*8)

class StudentManager:
    """ Manages a collection of Student objects: add, list, search, update """
    def __init__(self) -> None:
        self._students: list[Student] = []

    def find_by_roll_number(self, roll_number: int) -> Student | None:
        for student in self._students:
            if student.roll_number == roll_number:
                return student
        return None

    def add_student(self, name: str, roll_number: int, grade: str) -> Student:
        # Checking for duplicates, for roll numbers should unique
        if self.find_by_roll_number(roll_number) is not None:
            raise ValueError(f"A student with roll number {roll_number} already exists")
        student = Student(name, roll_number, grade)
        self._students.append(student)
        return student

    def display_all_students(self) -> None:
        """ Displays every student on the students list """
        if not self._students:
            print("No students to display")
            return
        print('='*8 + ' ALL STUDENTS ' + '='*8)
        for student in self._students:
            student.display_info()

    def update_grade(self, roll_number: int, new_grade: str) -> Student:
        student = self.find_by_roll_number(roll_number)
        if student is None:
            raise ValueError(f"No student found with roll number of {roll_number}")
        student.grade = new_grade
        return student

def menu(manager: StudentManager) -> None:
    """ Handles the main menu for the Student Management System """
    while True:
        try:
            print("\n" + "=" * 8 + " STUDENT MANAGEMENT MENU " + "=" * 8)
            print("1. Add new student")
            print("2. View all students")
            print("3. Search student by roll number")
            print("4. Update student's grade")
            print("5. Exit")
            print("=" * (16 + len(" STUDENT MANAGEMENT MENU ")))

            choice: str = input("Select an option (q to quit): ").strip()

            if choice.lower() in ('q','quit','exit'):
                print('\nThanks for using Student Manager')
                return
            if choice == '1':
                name: str = input('Enter name: ')
                while True:
                    try:
                        roll_number: int = int(input("Enter roll number: "))
                        if roll_number < 0:
                            raise ValueError("Roll number cannot be negative value")
                        break
                    except ValueError as err:
                        print(f"[Error] {err}. Roll number must be a valid non-negative whole number" )
                    except (KeyboardInterrupt, EOFError):
                        print("\nSession interrupted. Exiting gracefully...")
                        return
                while True:
                    grade: str = input("Enter grade: ")
                    if grade.strip().upper() not in Student.VALID_GRADES:
                        print("Grade must be (A/B/C/D/F)")
                        continue
                    break
                try:
                    manager.add_student(name, roll_number, grade)
                    print("Student added succesfully!")
                except (ValueError, TypeError) as err:
                    print(f"[Error] {err}")
            elif choice == '2':
                manager.display_all_students()
            elif choice == '3':
                while True:
                    try:
                        roll_number: int = int(input("Enter roll number to search for: "))
                        if roll_number < 0:
                            raise ValueError("Roll number cannot be non-negative value")
                        break
                    except ValueError as err:
                        print(f"[Error] {err}. Roll number must be a valid non-negative whole number.")
                student = manager.find_by_roll_number(roll_number)
                if student is None:
                    print("No student found with that roll number")
                else:
                    student.display_info()
            elif choice == '4':
                while True:
                    try:
                        roll_number: int = int(input("Enter roll number: "))
                        break
                    except ValueError as err:
                        print(f"[Error] {err}. Roll number must be a valid whole number.")
                while True:
                    new_grade: str = input("Enter new grade: ")
                    if new_grade.strip().upper() not in Student.VALID_GRADES:
                        print("Grade must be (A/B/C/D/F)")
                        continue
                    break
                try:
                    manager.update_grade(roll_number, new_grade)
                    print("Grade updated successfully")
                except (ValueError, TypeError) as err:
                    print(f"[Error] {err}")
            elif choice == '5':
                print('\nThanks for using Student manager')
                return
            else:
                print("[Error] Invalid option. Option has to be between 1-5 range.")
        except (KeyboardInterrupt, EOFError):
            print("\nSession interrupted. Exiting gracefully...")
            return
def main() -> None:
    """ Handles the initialization of the Student Management System """
    print(f"{'=' * 8} WELCOME TO THE STUDENT MANAGER {'=' * 8}")
    manager = StudentManager()
    manager.add_student("Jonas Kahnwald", 1, "A")
    manager.add_student("Martha Nielsen", 2, "B")
    manager.add_student("Mikkel Nielsen", 3, "C")
    manager.add_student("Magnus Nielsen", 4, "D")
    manager.add_student("Franziska Doppler", 5, "B")
    manager.add_student("Elisabeth Doppler", 6, "F")
    menu(manager)

if __name__ == "__main__":
    main()