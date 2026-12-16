# - Accepts a patient's name and age.
# - Saves the information in a JSON file.
# - Reads the file.
# - Displays the saved patient details.
import json
name=input("Enter Patient Name: ")
age=int(input("Enter Patient Name: "))
patient={
    "Name":name,
    "Age":age
}
with open("patient.json","w") as file:
    json.dump(patient,file,indent=2)
print("\nData is saved in json formate")

with open("patient.json","r") as file:
    data=json.load(file)
    print("\n____Patient Details____")
    print(patient)
    print("Name: ", data["Name"])
    print("Age: ", data["Age"])
file.close()