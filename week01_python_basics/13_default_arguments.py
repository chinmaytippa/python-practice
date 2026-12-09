def patient_BMI(weight,height=1.65):
    bmi=weight/(height*height)
    return bmi
print(patient_BMI(60))
print(patient_BMI(85,1.75))