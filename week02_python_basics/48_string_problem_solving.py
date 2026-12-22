#Write a Python program that accepts a string from the user and prints the string in reverse order.
word=input("Enter a string: ")
print("Reversed string:",word[::-1])

# Write a Python program that accepts a string and counts the number of vowels and consonants.

text=input("Enter a string: ")
Vowels=0
Consonants=0
for i in text:
    if i.lower() in "aeiou":
        Vowels+=1
    elif i.isalpha():
        Consonants+=1
print("vowels:",Vowels)
print("consonents:",Consonants)

#Write a Python program to check whether a given word is a palindrome.
word=input("Enter the string: ")
if word.lower()==word[::-1].lower():
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")

# Write a Python program that accepts a string and counts how many times each character appears.
word=input("Enter a string: ")
frequency={}
for i in word:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
for key,value in frequency.items():
    print(key,":",value)

#Write a Python program that finds the first character that appears only once in a given string.
word=input("Enter a string:")
frequency={}
for i in word:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
for i in frequency:
    if frequency[i]==1:
        print("First non-repeating character:",i)
        break