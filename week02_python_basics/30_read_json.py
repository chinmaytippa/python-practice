import json
with open("patient.json","r") as file:
    patient=json.load(file)
print(patient)
print(patient["name"])