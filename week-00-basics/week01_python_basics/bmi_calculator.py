weight=float(input("Weight in kg:"))
height=float(input("Height in metres:"))
bim=weight/(height**2)
print(f"BIM: {bim:.2f}")
if bim< 18.5:
    print("Category: Under Weight")
elif bim<25:
    print("Category: Normal")
elif bim<30:
    print("Category: Over Weight")
else:
    print("Category: Obese")