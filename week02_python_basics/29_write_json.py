import json
patient={
    "name": "Anu",
    "age": 25,
    "temperature": 98.6,
    "heart_rate": 75
}
with open("Patient.json","w",newline="") as file:
    json.dump(patient,file,indent=4)