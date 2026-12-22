class Patient():

    def __init__(self, name, age, weight, height):
        self.name = name
        self.age = age
        self.weight = weight
        self.height = height

    def calculate_bmi(self):
        bmi = self.weight / (self.height * self.height)
        return bmi

    def display_details(self):
        print("Patient Name:", self.name)
        print("Age:", self.age)
        print("Weight:", self.weight, "kg")
        print("Height:", self.height, "m")
        print("BMI:", round(self.calculate_bmi(), 2))
        print("----------------------")


patient_1 = Patient("Anu", 25, 60, 1.65)
patient_2 = Patient("Ravi", 30, 70, 1.75)
patient_3 = Patient("Priya", 22, 50, 1.60)
patient_4 = Patient("Kiran", 35, 80, 1.70)
patient_5 = Patient("Meena", 28, 55, 1.62)

patient_1.display_details()
patient_2.display_details()
patient_3.display_details()
patient_4.display_details()
patient_5.display_details()