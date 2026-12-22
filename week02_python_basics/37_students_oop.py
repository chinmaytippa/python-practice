# Create a class called Student.

# Requirements:
# 1. Create an __init__() method.
# 2. Accept name, roll_number, and marks.
# 3. Store them using self.
# 4. Create a method called display_details() to print all student details.
#  5. Create two objects with different student information.
class Student():
    def __init__(self,name,roll_number,marks):
        self.name=name
        self.roll_number=roll_number
        self.marks=marks
    def display_details(self):
        print("Student Name:",self.name)
        print("Roll_Number:",self.roll_number)
        print("Marks:",self.marks)
        print("-----------------------")

student_1=Student("indu",101,97)
student_2=Student("Niharika",102,98)
student_1.display_details()
student_2.display_details()