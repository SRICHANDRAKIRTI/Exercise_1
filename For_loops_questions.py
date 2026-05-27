#----------------------------------------------EASY----------------------------------------------
#EX NO1
'''n=int(input())
for i in range(n+1):
    print(i)'''

#EX NO2
'''n=int(input())
for i in range(1,n+1):
    if i%2==0:
        print(i,end=" ")'''

#EX NO3
'''n=int(input())
a=0
for i in range(1,n+1):
    a+=i
print(a)'''

#EX NO4
'''n=int(input())
for i in range(1,11):
    print(i,"x",n,"=",i*n)'''

#EX NO5
'''n=int(input())
fact=1
if n==1:
    print(fact)
else:
    for i in range(2,n+1):
        fact*=i
    print(fact)'''

#EX NO6
'''a=int(input())
c=0
while a>0:
    a//=10
    c+=1
print(c)'''

#EX NO7
'''n=int(input())
a=0
while n>0:
    b=n%10
    a=a*10+b
    n//=10
print(a)'''

#EX NO8
'''n=int(input())
a=0
while n>0:
    b=n%10
    a+=b
    n//=10
print(a)'''

#EX NO9
'''n=int(input())
for i in range(1,n+1):
    print(i*i,end=" ")'''

#EX NO 10
'''n=int(input())
for i in range(1,n+1):
    if i%2 !=0:
        print(i,end=" ")'''

#EX NO11
'''n=int(input())
for i in range(1,n+1):
    if n%i==0:
        print(i,end=" ")'''

#EX NO12
'''n=int(input())
if n==1 or n==2:
    print("Prime number")
else:
    for i in range(2,(n//2)+1):
        if n%i==0:
            print("not a prime number")
            break
    else:
        print("prime")'''

#EX NO 13
'''n=int(input())
for i in range(1,n+1):
    print("*",end="")'''

#EX NO 14
'''n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()'''

#EX NO 15
'''a,b=map(int,input().split())
print(a**b)'''

#-----------------------------------------------------MEDIUM------------------------------------
#EX NO1
'''n=int(input())
valid=0
invalid=0
amt=0
for _ in range(n):
    a=int(input())
    if a>0 and a%100==0:
        valid+=1
        amt+=a
    else:
        invalid+=1
print(valid)
print(invalid)
print(amt)'''

#EX NO2
'''n=int(input())
while n>10:
    tot=0
    while n>0:
        tot+=n%10
        n//=10
    n=tot
print(n)'''

#EX NO3
'''n,k=map(int,input().split())
amt=0
c=0
for _ in range(n):
    a=int(input())
    if a>k:
        c+=1
        amt+=a
    else:
        amt+=a
print(c)
print(amt)'''

#EX NO4
'''n=int(input())
low=0
normal=0
high=0
for _ in range(n):
    a=int(input())
    if a<100:
        low+=1
    elif a>=100 and a<300:
        normal+=1
    elif a>=300:
        high+=1
print(low,normal,high)'''

#EX NO5
'''n=int(input())
org=n
a=0
while n>0:
    b=n%10
    a=a*10+b
    n//=10
print(a)
if a==org:
    print("Palindrome")
else:
    print("Not a Plaindrome")'''

#EX NO6
'''l,r=map(int,input().split())
a=0
for i in range(l,r+1):
    for j in range(2,(i//2)+1):
        if i%j==0:
            break
    else:
        a+=1
print(a)'''

#EX NO7
'''l,r=map(int,input().split())
c=0
for i in range(l,r+1):
    a=0
    for j in range(1,i):
        if i%j==0:
            a+=j
    if a==i:
        print(i)
        c+=1
print(c)'''

#EX NO 8
'''n=int(input())
org=n
A=0
while n>0:
    a=0
    b=n%10
    n//=10
    fact=1
    for i in range(1,b+1):
        fact=fact*i
    a+=fact
    A+=a
if org==A:
    print("Strong Number")
else:
    print("Not a Strong Number")'''

#EX NO9
'''l,r=map(int,input().split())
c=0
for i in range(l,r+1):
    org=i
    temp=i
    d=0
    if i<10:
        d=1
    else:
        while i>0:
            d+=1
            i//=10
    a=0
    while temp>0:
       a+=(temp%10)**d
       temp//=10
    if a==org:
        c+=1
print(c)'''

#EX NO10
p,d,m=map(int,input().split())
while m>0:
    dis_amount=(p*d)/100
    p-=dis_amount
    m-=1
print(p)
