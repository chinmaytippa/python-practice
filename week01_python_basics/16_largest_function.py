def largest_number(a,b,c):
    if a>b & a>c:
        return a
    elif b>a & b>c:
        return b
    else :
        return c
print(largest_number(456,864,904))