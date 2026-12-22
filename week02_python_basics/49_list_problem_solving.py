#Write a Python program that accepts 5 numbers from the user, stores them in a list, and finds the largest number without using the built-in max() function.
# num=[]
# for i in range(5):
#     numbers=int(input("Enter five numbers: "))
#     num.append(numbers)
# num.sort()
# print("Largest number:",num[-1])

#Write a Python program that accepts 5 numbers from the user, stores them in a list, and finds the smallest number without using the built-in min() function.

# numbers=list(map(int,input("Enter 5 numbers: ").split(",")))

# smallest = numbers[0]

# for num in numbers:
#     if num <smallest:
#         smallest= num

# print("smallest number:", smallest)

# Write a Python program that accepts 5 numbers from the user, stores them in a list, and calculates:
# 1. Sum of all numbers.
# 2. Average of all numbers.

# numbers = list(map(int, input("Enter 5 numbers: ").split(",")))
# total=0
# for i in numbers:
#     sum+=i
# print("Sum:",total)
# average=sum/(len(numbers))
# print("Average",average)

# Write a Python program that accepts numbers from the user and removes duplicate values from the list.
# numbers = list(map(int, input("Enter 5 numbers: ").split(",")))
# unique_list=[]
# for num in numbers:
#     if num not in unique_list:
#         unique_list.append(num)

# print("Original list:",numbers)
# print("List after removing duplicates:",unique_list)

# Write a Python program that accepts numbers from the user, stores them in a list, and finds the second largest unique number.Do not use sort() or max().
numbers = list(map(int, input("Enter 5 numbers: ").split(",")))

largest = numbers[0]
second_largest = None

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num

    elif num != largest and (second_largest is None or num > second_largest):
        second_largest = num

if second_largest is None:
    print("There is no second largest unique number.")
else:
    print("Largest number:", largest)
    print("Second largest number:", second_largest)