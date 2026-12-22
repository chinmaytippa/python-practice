# Write a Python program that:
# 1. Creates a dictionary containing 5 students and their marks.
# 2. Prints all student names and marks using a for loop.
# 3. Calculates and prints the total marks.
# 4. Calculates and prints the average marks.

# Students={
#     "Anu" : 85,
#     "Ravi" : 90,
#     "Priya" : 78,
#     "Kiran ": 95,
#     "Meena" : 88
# }
# total=0
# for name, marks in Students.items():
#     print(name, ":", marks)
# for values in Students.values():
#     total+=values
# print("Total Marks: ",total)
# average=total/(len(Students))
# print("Average: ",average)

# Write a Python program that accepts a sentence from the user and counts how many times each word appears using a dictionary.
# sentence=input("Enter a sentence:").lower().split()
# frequency={}
# for word in sentence:
#     if word in frequency:
#         frequency[word]+=1
#     else:
#         frequency[word]=1
# for key,value in frequency.items():
#     print(key,":",value)

# Write a Python program that:
# 1. Creates a dictionary containing 5 students and their marks.
# 2. Finds the student who scored the highest marks.
# 3. Prints the student's name and marks.
# 4. Do not use max(). Use a for loop and if condition.

# students={
#     "Anu": 85,
#     "Ravi": 90,
#     "Priya": 78,
#     "Kiran": 95,
#     "Meena": 88
# }
# largest=0
# top_student=""
# for name,marks in students.items():
#     if marks>largest:
#         largest=marks
#         top_student=name
# print("Student with highest marks:", top_student)
# print("Highest marks:", largest)

# Write a Python program that:
# 1. Creates a dictionary containing 5 students and their marks.
# 2. Finds the student who scored the lowest marks.
# 3. Prints the student's name and marks.
# 4. Do not use min(). Use a for loop and if condition.

# students={
#     "Anu": 85,
#     "Ravi": 90,
#     "Priya": 78,
#     "Kiran": 95,
#     "Meena": 88
# }
# lowest = list(students.values())[0]
# least_student = list(students.keys())[0]
# for name,marks in students.items():
#     if marks<lowest:
#         lowest=marks
#         least_student=name
# print("Student with lowest marks:", least_student)
# print("lowest marks:", lowest)

# Find students who scored above the average marks.

# Write a Python program that:
# 1. Creates a dictionary containing 5 students and their marks.
# 2. Calculates the average marks.
# 3. Finds students whose marks are greater than the average.
# 4. Prints their names and marks.

# students={
#     "Anu": 85,
#     "Ravi": 90,
#     "Priya": 78,
#     "Kiran": 95,
#     "Meena": 88
# }
# total=0
# for marks in students.values():
#     total+=marks
# average=total/(len(students))
# print("Average Marks",average)
# for key,value in students.items():
#     if average<value:
#         print(key,":",value)

# Write a Python program that:
# 1. Creates a dictionary containing five students and their marks.
# 2. Accepts a student name from the user.
# 3. Searches for that student in the dictionary.
# 4. If found, displays their name and marks.
# 5. Otherwise, prints "Student not found!".

students={
    "Anu": 85,
    "Ravi": 90,
    "Priya": 78,
    "Kiran": 95,
    "Meena": 88
}
found=False
name=input("Enter the name:").lower()
for student in students:
    if name==student.lower():
        print("Student Found!")
        print(student[name])
        found=True
        break
   
if not found:
    print("Student not found!")

# Write a Python program that:
# 1. Creates a dictionary containing five students and their marks.
# 2. Accepts a student name from the user.
# 3. Accepts the student's new marks.
# 4. Updates the marks if the student exists.
# 5. If the student doesn't exist, prints "Student not found!".
# 6. Displays the updated dictionary.

# students={
#     "Anu": 85,
#     "Ravi": 90,
#     "Priya": 78,
#     "Kiran": 95,
#     "Meena": 88
# }
# name=input("Enter the name:").lower()
# new_marks=int(input("Enter the marks: "))
# found=False
# for student in students:
#     if name==student.lower():
#         students[student]=new_marks
#         print("Marks updated successfully!")
#         found=True
#         break
# if not found:
#     print("student not found!")
# print("Updated student records:")
# print(students)