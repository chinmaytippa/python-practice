import csv
with open("patient.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerow(["Name","Age","Temperature"])
    writer.writerow(["Niharika",20,97.8])
    writer.writerow(["Sahithi",25,90])
    writer.writerow(["Uma",30,101.4])
    