# Build a small Hospital Management System using Python classes, objects, inheritance and lists.

# Part 1 – Create a parent class called Person.

# Requirements:
# - Accept name and age using __init__().
# - Store them as instance attributes.
# Part 2 – Create a child class called Doctor.

# Requirements:
# - Inherit from Person.
# - Accept name, age and specialization.
# - Use super() to initialize name and age.
# - Store specialization as an instance attribute.
# - Create a __str__() method to return doctor details in a readable format.
# Part 3 – Create another child class called Patient.

# Requirements:
# - Inherit from Person.
# - Accept name, age and disease.
# - Use super() to initialize name and age.
# - Store disease as an instance attribute.
# - Create a __str__() method to return patient details in a readable format.
# Part 4 – Create objects and store them in lists.

# Requirements:
# - Create two Doctor objects.
# - Create three Patient objects.
# - Create a list called doctors and store both Doctor objects inside it.
# - Create a list called patients and store all three Patient objects inside it.
# Part 5 – Display hospital records.

# Requirements:
# - Display the heading HOSPITAL MANAGEMENT SYSTEM.
# - Use a for loop to display all doctor details.
# - Use another for loop to display all patient details.
# - Use print() to display each object directly.
class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
class Doctor(Person):
    def __init__(self,name,age,specialization):
        super().__init__(name,age)
        self.specialization=specialization
    def __str__(self):
        return (f"Doctor Name: {self.name}\n"
                f"Age: {self.age}\n"
                f"specialization: {self.specialization} \n")
class Patient(Person):
    def __init__(self,name,age,disease):
        super().__init__(name,age)
        self.disease=disease
    def __str__(self):
        return (f"Patient Name: {self.name}\n"
                f"Age: {self.age}\n"
                f"Disease: {self.disease} \n")
doctor_1=Doctor("Dr. Malli",45,"Cardiologist")
doctor_2=Doctor("Dr. Indu",38,"Neurologist")
patient_1=Patient("Niharika",25,"Fever")
patient_2=Patient("Pavani",20,"Headache")
patient_3=Patient("Jyothi",23,"Low BP")
doctors=[doctor_1,doctor_2]
patients=[patient_1,patient_2,patient_3]
print("=====HOSPITAL MANAGEMENT SYSTEM=====")
print("\n----- DOCTOR DETAILS -----")
for doctor in doctors:
    print(doctor)
print("----- PATIENT DETAILS -----")
for patient in patients:
    print(patient)