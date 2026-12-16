# For 1 to 50: print Fizz if divisible by 3, Buzz if by 5, FizzBuzz if both, else the number

for i in range(1,51):
    if i%3==0 and i%5==0:
        print("FizzBizz")
    elif i%5==0:
        print("Buzz")
    elif i%3==0:
        print("Fizz")
    else:
        print(i)