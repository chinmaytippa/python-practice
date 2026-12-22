# Try this without copying the complete code:

# Question: Can you create a method called is_healthy() that returns:
# - "Healthy" if BMI is between 18.5 and 24.9.
# - "Not in normal range" otherwise.
# Hint: Use if, else, and return.

class Patient():
    def __init__(self, name, age, weight, height):
            self.name = name
            self.age = age
            self.weight = weight
            self.height = height
    def calculate_bmi(self):
            bmi = self.weight / (self.height * self.height)
            self.bmi=bmi
            return bmi
    def is_healthy(self):
           if 18.5<= self.bmi <24.9:
                  return "healthy"
           else:
                  return "Not in normal range"
    def display_details(self):
            print("Patient Name:", self.name)
            print("Age:", self.age)
            print("Weight:", self.weight, "kg")
            print("Height:", self.height, "m")
            print("BMI:", round(self.bmi, 2))
            print("Health Status:",self.is_healthy())
            print("----------------------")

patient_1=Patient("anu",25,60,1.62)
patient_1.calculate_bmi()
patient_1.is_healthy()
parient_2=Patient("kiran",35,80,1.7)
parient_2.calculate_bmi()
parient_2.is_healthy()
patient_1.display_details()
parient_2.display_details()
        