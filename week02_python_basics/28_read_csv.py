# import csv
# with open("patient.csv","r") as file:
#     content=csv.reader(file)

#     for row in content:
#         print(row)

#     print(row[0])


import csv
with open("patient.csv","r") as file:
    content=csv.DictReader(file)
    for row in content:
        print(row["Name"])
        print(row["Age"])