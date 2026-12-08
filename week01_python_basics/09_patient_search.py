patients = [
    {"name": "Anu", "age": 25, "temperature": 98.6, "heart_rate": 75},
    {"name": "Ravi", "age": 30, "temperature": 99.1, "heart_rate": 80},
    {"name": "Priya", "age": 22, "temperature": 98.4, "heart_rate": 72},
    {"name": "Kiran", "age": 35, "temperature": 100.2, "heart_rate": 90},
    {"name": "Meena", "age": 28, "temperature": 98.8, "heart_rate": 78}
]
search_name=input("Enter the patient Name:")
for patient in patients:
    if patient["name"] is not None and patient["name"].lower() == search_name.lower():
        print("Patient Found!")
        print("Name:",patient["name"])
        print("Age",patient["age"])
        print("Temperature:",patient["temperature"])
        print("Heart_rate",patient["heart_rate"])
if patient not in patients:
    print("Patient not found")