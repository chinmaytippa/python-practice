import json
student = {
    "name": "Indu",
    "age": 21,
    "course": "AIML",
    "goal": "Computer Vision Engineer"
}
with open("student.json","w",newline="") as file:
    json.dump(student,file,indent=4)

import json
with open("student.json","r",newline="") as file:
    content=json.load(file)
    print(student)
    print(student["name"])
