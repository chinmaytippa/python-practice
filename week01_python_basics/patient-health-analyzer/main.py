import json
from pathlib import Path
FILE_PATH=Path(__file__).with_name("patients.json")
def load_patients():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Patient file not found. Starting with empty records.")
        return []

    except json.JSONDecodeError:
        print("Patient file is invalid. Starting with empty records.")
        return []


patients = load_patients()
def save_patients():
    try:
        with open(FILE_PATH,"w") as file:
            json.dump(patients,file,indent=4)
        print("patient records saved successfully")
    except OSError:
        print("Unable to save the patient records!")

def bmi_calculator(weight,height):
    height_m=height/100
    bmi=weight/(height_m**2)
    return bmi
def get_category_bmi(bmi):
    if bmi<18.5:
        return "under weight!"
    elif bmi<25:
        return "normal weight!"
    elif bmi<30:
        return "overweight!"
    else:
        return "0besity"
def get_valid_age():
    while True:
        try:
            age=int(input("Enter your age: "))
            if age<=0:
                print("Agw must be grater than zero ")
            else:
                return age
        except ValueError:
            print("Please enter a valid age using numbers!")


def get_valid_measurement(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Value must be greater than zero!")
            else:
                return value

        except ValueError:
            print("Please enter a valid number!")
def add_patient():
    print("----Add patient records----")
    name=input("Enter patient Name: ")
    age=get_valid_age()
    weight=get_valid_measurement("Enter patient weight in kg: ")
    height=get_valid_measurement("Enter patient in cm: ")
    if age<0 or weight<0 or height<0:
        print("Age,Weight and Height must grater than zero")
        return
    bmi=bmi_calculator(weight,height)
    category=get_category_bmi(bmi)
    patient={

        "Name":name,
        "Age":age,
        "Weight":weight,
        "Height":height,
        "BMI":bmi,
        "Category":category
}
    save_patients
    print("\nPatient added successfully")
    print("BMI:", round(bmi, 2))
    print("Category:", category)
def view_patient():
    print("---view payient records---")
    if len(patients)==0:
        print("No patient records available")
    else:
        for index,patient in enumerate(patients,start=1):
            print("patient",index)
            print("patinet name",patient["Name"])
            print("patinet age",patient["Age"])
            print("patinet weight",patient["Weight"],"kg")
            print("patinet Height",patient["Height"],"cm")
            print("BMI:", round(patient["BMI"], 2))
            print("Category:", patient["Category"])


while True:
    print("\n===== PATIENT HEALTH ANALYZER =====")
    print("1.Add patient")
    print("2.view patient")
    print("3.exit")
    choice = input("Enter your choice: ").strip()
    if choice=="1":
        add_patient()


    elif choice=="2":
        view_patient()


    elif choice=="3":
        print("Thank you for using patient health analyzer!")
        break


    else:
        print("Invalid choice. Please select 1, 2 or 3.")

