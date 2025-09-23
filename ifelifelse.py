a=int(input("Enter a number(a):"))
b=int(input("Enter another number(b):"))
if a>b:
    print("a is greater")
elif a<b:
    print("b is greater")
else: 
    print("EQUAL")


age=int(input("Enter age:"))
if age<13: 
    print("Child")
elif age<20>13:
    print("Teenager")
else:
    print("Adult")


age=int(input("Enter the age:"))
if age<2:
    print("Infant")
elif age<4>2:
    print("Toddlers")
elif age<13>4:
    print("Child")
elif age<20>13:
    print("Teenager")
elif age>60:
    print("Senior Citizen")


A=int(input("Enter value of side A:"))
B=int(input("Enter value of side B:"))
C=int(input("Enter value of side C:"))
if A==B==C:
    print("Equilateral Triangle")
elif A==B!=C:
    print("Isoceles Triangle")
elif A!=B==C:
    print("Isoceles Triangle")
elif A!=B!=C:
    print("Scalar Triangle")