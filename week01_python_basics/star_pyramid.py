# Print a centered pyramid
n=int(input("enter the number of rows: "))
for i in range(1,n+1):
    space=" "*(n-i)
    star="*"*(2*i-1)
    print(space+star)