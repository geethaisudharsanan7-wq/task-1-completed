'''#3)Check whether a number is positive, negative or zero.

number=int(input("Enter the number:"))

if number>0:
	print("the number is positive")
elif number<0:
	print("the number is negative")
elif number==0:
	print("the number is zero")
else:
	print("invalid ")'''
	
'''#2) Check whether a number is even or odd.
number=int(input("enter the number:"))

if number%2==0:
	print("the number is even")
else:
	print("the number is odd")'''
	
'''#3) Find the largest of two numbers.
a=int(input("enter the number "))
b=int(input("enter the number"))
if a>b:
	print("the A is largest number:",a)
elif a<b:
	print("the B is largest number:",a)
else:
	print("invalid ")'''
	
'''#4)* Display a grade based on marks

mark=int(input("enter your mark:"))

if mark>90:
	print("Excellent")
elif mark>=50 or mark<=80:
	print("good")
elif mark<50:
	print("Average")
elif mark<35:
	print("fail")
else:
	print("invalid")'''
	
'''#5) Display the day based on a number (1–7).

number=int(input("enter the number:"))

if number==1:
	print("monday")
elif number==2:
	print("Tuesday")
elif number==3:
	print("wedesday")
elif number==4:
	print("Thuresday")
elif number==5:
	print("friday")
elif number==6:
	print("satday")
elif number==7:
	print("sunday")
else:
	print("invalid")'''
	
'''#6)* Check whether a person is a child, adult or senior citizen.

age=int(input("enter your age:"))

if age >=60:
	print("senior citizen")
elif age>=18:
	print("adult")
elif age<18:
	print("Child")
else:
	print("invalid")'''
	
'''#7);* Create a simple calculator using `if-elif-else`.

number_frist=int(input("enter the number :"))
number_second=int(input("enter the number:"))
operator=(input("enter the number (+,*,/,-,):"))

if operator=='+':
	print(number_frist+number_second,"add")
elif operator=='-':
	print(number_frist-number_second,"sub")
elif operator=='*':
	print(number_frist*number_second,"mul")	
elif operator=='/':
	print(number_frist/number_second,"div")
else:
	print("invalid")'''
	
'''#8)* Check whether a number is divisible by 5 or 10.

number=int(input("enter the number:"))

if number%5==0:
	print("divisible by 5")
elif number%10==0:
	print("divisible by 10")
else:
	print("not divisible by 5 or 10")'''



'''#2) Nested if-else

#1)check whether a person is eligible to vote if eligible,check whether they are above 60.

age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
    if age > 60:
        print("You are also above 60 (senior citizen).")
    else:
        print("You are not above 60.")
else:
    print("You are not eligible to vote.")'''

'''#2) Check username and password

username=str(input("enter the username:"))
password=int(input("enter the password:"))

if username=='sudharshan':
    print("your username is right")
elif password==2016:
    print("your password is right")
else:
    print("invalid")
'''
'''#3)Check whether a student passed. If passed, check whether they scored above 80.

marks = int(input("Enter marks: "))
pass_mark = 35

if marks >= pass_mark:
    if marks > 80:
        print("Passed with goodmark (scored above 80)")
    else:
        print("Passed (80 below)")
else:
    print("Fail")'''
'''
#4)Check whether a person is eligible for a driving licence.
age = int(input("Enter age: "))

if age >= 18:
    passed_test = input("Have you passed the driving test? (yes/no): ")
    if passed_test == "yes":
        print("Eligible for a driving licence")
    else:
        print("Age requirement met, but not eligible until you pass the driving test")
else:
    print("Not eligible for a driving licence (must be at least 18)")'''

'''#5)Check whether two numbers are equal. If not, display the largest.
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a == b:
    print("Both numbers are equal.")
else:
    if a > b:
        print(a,"a is the largest.")
    else:
        print(b,"b is the largest.")'''

'''
#6)Check ATM PIN. If correct, check the account balance.
pin=int(input("enter your pin:"))

if pin==420:
    print("you canncheck the account balance.")
else:
    print("incorrect pin")'''
'''
#7)Check whether a person is eligible for a job based on age and qualification.
age=int(input("enter your age: "))
qualification=input("enter your qualification:")

if age>18 and qualification=="bsc.cs(AI&DS)":
    print("your are eligible for the job")
else:
    print("your are not eligible for the job")'''


# Part 3: For Loop – Increment
#Print numbers from 1 to 10.
'''for i in range(1,11):
    print(i)
    '''
#Print even numbers from 1 to 20.
'''for i in range(1,21):
    if i%2==0:
        print(i)'''

#Print odd numbers from 1 to 20.

'''for i in range(1,21):
    if i%2!=0:
        print(i)'''
#Print numbers from 5 to 50 with an increment of 5.
'''for i in range(5,51,5):
    print(i)'''
#Print the multiplication table of 2.
'''for i in range(1,11):
    print(i,'x2','=',i*2)
'''
#Find the sum of numbers from 1 to 10.

'''
sum=0
for i in range(1,11):
    sum+=i
    print(sum)'''
#)Print the square of numbers from 1 to 10.
'''for i in range(1,11):
    print(i**2)'''

#Print the word "Python" 5 times.
'''for i in range(5):
    print("python")'''

#Part 4: For Loop – Decrement
#Print numbers from 10 to 1.

'''for i in range(10,0,-1):
    print(i)'''

#Print even numbers from 20 to 2 in reverse order.
'''
for i in range(20,1,-1):
    if i%2==0:
        print(i)
'''

#print odd numbers from 19 to 1 in reverse order.
'''
for i in range(20,1,-1):
    if i%2!=0:
        print(i)'''
#Print numbers from 50 to 10 with a decrement of 10.
'''
for i in range(50,9,-10):
    print(i)'''
#Print the multiplication table of 5 in reverse order
'''
for i in range(10,0,-1):
    print(i,'x2','=',i*5)'''

#Print a countdown from 10 to 0
'''
for i in range(10,-1,-1):
    print(i)'''
#Print numbers from 100 to 50 with a decrement of 5.
'''
for i in range(100,49,-5):
    print(i)'''
#print the word "Welcome" 5 times using a loop.

'''
for i in range(5):
    print("welcome")'''
