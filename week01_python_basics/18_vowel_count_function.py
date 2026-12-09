# def vowel_count(words):
#     count=0
#     vowels=["a","e","i","o","u"]
#     for word in words.lower():
#         if word in vowels:
#              count+=1
#     return count
# print(vowel_count("Education"))
    

def vowel_count(letters):
    count=0
    for letter in letters.lower():
        if letter in "a e i o u":
            count+=1
    return count
print(vowel_count("Education"))