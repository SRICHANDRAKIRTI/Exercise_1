#Q13. Write a C program to remove all zeroes from a given number.
n=int(input())
a=str(n)
b=""
for i in a:
    if int(i)!=0:
        b+=i
print(int(b))
