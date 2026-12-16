import csv
with open("students.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerow(["Name","Age","Mark"])
    writer.writerow(["Ravi","21","90"])
    writer.writerow(["Anu","25","80"])
    writer.writerow(["Niharika","20","95"])
    
import csv
with open("students.csv","r") as file:
    reader=csv.reader(file)
    for row in reader:
        print(row)



