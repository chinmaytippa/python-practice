# Create a parent class called Person.

# Requirements:
# - Accept name and age.
# - Create a method display_person().
# Create a child class called Student that inherits from Person.
# - Accept roll_number.
# - Use super() to initialize name and age.
# - Create a method display_student().

class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display_person(self):
        print("Name: ",self.name)
        print("Age: ",self.age)

class Student(Person):
    def __init__(self,name,age,roll_number):
        super().__init__(name,age)
        self.roll_number=roll_number
    def display_student(self):
        super().display_person()
        print("Roll_number:",self.roll_number)
student_1=Person("indu",20)
student_2=Student("Niharika",21,101)
student_1.display_person()
print("-----------------")
student_2.display_student()