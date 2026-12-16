# Check if two words are anagrams

a=input("Enter the first Word: ")
b=input("Enter the second Word: ")
if sorted(a.lower()) == sorted(b.lower()):
    print("This is an Anagram")
else:
    print("This is Not an Anagram")