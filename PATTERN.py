# SAND CLOCK
'''n=int(input())
for i in range(n,-1,-1):
    for j in range(n-i-1+1):
        print(" ",end=" ")
    for j in range(2*i+1):
        print("*",end=" ")
    print()
for i in range(1,n+1):
    for j in range(n-i-1+1):
        print(" ",end=" ")
    for j in range(2*i+1):
        print("*",end=" ")
    print()'''

#RIGHT TRIANGLE
'''n=int(input())
for i in range(n):
    print("*"*i,end=" ")
    print()'''

#INVERSE RIGHT TRIANGLE
'''n=int(input())
for i in range(n,-1,-1):
    print("*"*i,end=" ")
    print()'''

#DIAGNAL
'''n=int(input())
for i in range(n):
    for j in range(n):
        if i==j:
            print("*",end="")
        else:
            print(" ",end="")
    print()'''

#SQUARE PATTERN
'''n=int(input())
for i in range(n):
    for j in range(n):
        print("*",end="")
    print()'''

#BORDER OF THE SQUARE
'''n=int(input())
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()'''

#PYRAMID
'''n=int(input())
for i in range(n):
    for j in range(n-i-1+1):
        print(" ",end="")
    for j in range(2*i+1):
        print("*",end="")
    print()'''

#INVERSE PYRAMID
n=int(input())
for i in range(n,-1,-1):
    for j in range(n-i-1+1):
        print(" ",end="")
    for j in range(2*i+1):
        print("*",end="")
    print()
    

    
