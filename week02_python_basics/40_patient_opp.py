# Create a class called Patient.

# Requirements:
# 1. Accept name, age, weight, and height.
# 2. Create a method called calculate_bmi().
# 3. Calculate BMI using:
# \[
# BMI = \frac{weight}{height \times height}
# \]

# Here, height must be in metres.
# 4. Create a method called display_details() to display patient information and BMI.
# 5. Create two patient objects.

class Patient():
    def __init__(self,name,age,weight,height):
        self.name=name
        self.age=age
        self.weight=weight
        self.height=height
    def claculate_bmi(self):
        bmi=self.weight/(self.height*self.height)
        self.bmi=bmi
    def display_details(self):
        print("Patient Name:",self.name)
        print("Age",self.age)
        print("Weight",self.weight,"kg")
        print("Height",self.height,"m")
        print("BMI:",round(self.bmi,2))

patient_1=Patient("Anu",25,60,1.65)
patient_1.claculate_bmi()
patient_1.display_details()
