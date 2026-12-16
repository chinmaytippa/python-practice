import json
patient=[
        {
        "name": "Anu",
        "age": 25,
        "temperature": 98.6,
        "heart_rate": 75
    },
    {
        "name": "Ravi",
        "age": 30,
        "temperature": 99.1,
        "heart_rate": 80
    },
    {
        "name": "Priya",
        "age": 22,
        "temperature": 98.4,
        "heart_rate": 72
    }
]
with open("patient.json","w") as file:
    json.dump(patient,file,indent=4)
print("\n patient list saved successfully")

with open("patient.json","r") as file:
    patients=json.load(file)
    print("\n___Patient Details___")
    for patient in patients:
        print("Name: ",patient["name"])
        print("Age: ",patient["age"])
        print("Temperature: ",patient["temperature"])
        print("Heart_rate: ",patient["heart_rate"])
        print("--------------")
    