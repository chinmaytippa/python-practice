file=open("my_diary.txt","a")
file.write("\nBranch: AIML")
file.close()

file=open("my_diary.txt","r")

details=file.read()
print(details)

file.close()