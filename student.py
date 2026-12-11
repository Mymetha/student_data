class Student:
    # Constructor to initialize student details
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

        # Validate marks
        if not isinstance(marks, (int, float)) or isinstance(marks, bool):
            raise ValueError("Marks must be a number.")

        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100.")

    # Method to calculate grade
    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Needs improvement"

    # Method to display student details
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("----------------------")


# List to store several students
students = []

# Creating student objects
try:
    s1 = Student("Arun", 95)
    s2 = Student("Priya", 82)
    s3 = Student("Rahul", 65)
    s4 = Student("Anu", 40)

    students.extend([s1, s2, s3, s4])

    # Display each student's result
    for student in students:
        student.display()

except ValueError as e:
    print("Invalid input:", e)