word=input("Enter the word: ")
reversed_word=word[::-1]
if word==reversed_word:
    print("it is palindrome")
else:
    print("it is not a palindrome")