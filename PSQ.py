
"""Write a Python program to create a simple calculator that performs basic arithmetic
operations"""

a=int(input("enter a:"))
b=int(input("enter b"))
op=input("enter the operator")
if op=='+':
    print(f"a,b is:{a+b}")
elif op=='-':
    print(f"a,b is:{a-b}")
elif op=='*':
    print(f"a,b is :{a*b}")
elif op=='/':
    if a==0:
        print("invalid")
    else:
        print(f"a,b is :{a/b}")
else:
    print("invalid operator")



"""Write a Python program to find the sum of all elements in a given list using a while
loop"""

L1 = [11, 22, 33, 44, 55, 66, 77]
sum=0
i=0
while(i<=len(L1)):
    sum=sum+i
    i=i+1
print(sum)



# patterns for invert pyramid

for i in range(0,10):
    print(" "*(10-i),end=" ")
    for j in range(i):
        print("*",end=" ")
    print()
    

"""Write a Python program to determine loan eligibility based on a person’s salary and
credit score"""

sal=int(input("enter the sal:"))
#cs=int(input("enter the cs:"))
if sal>=30000:
    cs=int(input("enter the cs:"))
    if cs>=750:
        print("loan approved")
    elif 600<=cs<=749:
        print("loan approved with higher interest")
    else:
        print("loan rejected")
else:
    print("not eligible for loan")


"""Write a Python program to calculate a movie ticket price based on age and whether it
is a weekend.""" 

age=int(input("enter the age"))
weekend=input("enter the week (yes/no)").lower()
if age<=18:
    if weekend=='yes':
        print("150 rs")
    else:
        print("100")
elif 19<=age<=60:
    if weekend=='yes':
        print("350rs")
    else:
        print("300")
elif 61<=age<=80:
    if weekend=='yes':
        print("250 rs")
    else:
        print("200rs")
else:
    print("please takecare of your self")


