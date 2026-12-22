# Create a parent class called Person.
# - Accept name and age using the constructor .
# - Store the name and age as instance attributes.
# Create a child class called Patient.
# - Accept name, age, weight and height.
# - Use super() to initialize name and age.
# - Create calculate_bmi() that returns BMI.
# - Create __str__() to display patient details and BMI.
# - Create three Patient objects and print them.
class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
class Patient(Person):
    def __init__(self, name, age,weight,height):
        super().__init__(name, age)
        self.weight=weight
        self.height=height
    def calculate_bmi(self):
        bmi=self.weight/(self.height**2)
        return bmi
    def __str__(self):
        return f"Patient Name:{self.name}\nAge: {self.age}\nWeight: {self.weight}\nHeight: {self.height}\nBMI: {self.calculate_bmi():.2f} \n"
patient_1 = Patient("Anu", 25, 60, 1.65)
patient_2 = Patient("Ravi", 30, 75, 1.70)
patient_3 = Patient("Priya", 22, 45, 1.59)
print(patient_1)
print(patient_2)
print(patient_3)