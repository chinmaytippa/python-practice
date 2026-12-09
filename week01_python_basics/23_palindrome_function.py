def is_palindrome(word):
    if word.lower() == word.lower()[::-1]:
        return "Palindrome"
    else:
        return "Not a palindrome"

print(is_palindrome("madam"))
print(is_palindrome("python"))