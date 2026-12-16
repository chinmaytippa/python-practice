# Print the table for 1 to 10 in a grid
for i in range(1,11):
    for j in range(1,11):
        print(f"{i*j:4}",end="")
    print()