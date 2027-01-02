def largest_of_three(a,b,c):
    if a >= b and a >= c:
        return a 
    elif b >= a and b >= c:
        return b
    else:
        return c

print(largest_of_three(5, 12, 9))
print(largest_of_three(30, 2, 7))
print(largest_of_three(4,4 ,1 ))
