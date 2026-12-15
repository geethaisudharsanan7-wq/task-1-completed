'''#1)Basic If-Else Questions
#1) Write a program to check whether a number is positive or negative.
number=int(input("enter the number:"))

if number>0:
    print("the number is positive")
else:
    print("the number is negative")'''


'''#2)* Check whether a number is odd or even
number=int(input("enter the number:"))

if number%2==0:
    print("the number is even")
else:
    print("the number is odd")'''


'''#4)Check whether a person is eligible to vote (age 18 or above).

name=input("enter your name:")
age=int(input("enter your age:"))

if age>18:
    print("your are eligible to vote")
else:
    print("your are not eligible to vote")'''



'''#5)Check whether a number is zero or non-zero.
number=int(input("enter the number:"))

if number==0:
    print("the number is zero")
else:
     print("the number is non zero")'''

'''#6) Check whether a student passed or failed (pass mark 35).
mark=int(input("enter your mark:"))
if mark>35:
    print("pass")
else:
    print("fail")'''


'''#7)Check whether a number is divisible by 5.
number=int(input("enter the number:"))
if number%5==0:
    print("the number is divisible by 5")
else:
    print("the number is not divisible by 5")'''

'''#8)Check whether a person is eligible for a driving licence.
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible for a driving licence.")
else:
    print("Not eligible for a driving licence.")'''
    


'''#2)If-Elif-Else Questions

a=int(input("Enter the number a:"))
b=int(input("Enter the number b:"))

if a>b:
    print("the biggest number is a",a)
elif a<b:
    print("the biggest number is b",b)
elif a==b:
    print("both are equal")
else:
    print("invailed number")'''

'''#10)Find the biggest among three numbers.

a = float(input("Enter the number a: "))
b = float(input("Enter the number b: "))
c = float(input("Enter the number c: "))

if a >= b and a >= c:
    print("The biggest number is a:", a)
elif b >= a and b >= c:
    print("The biggest number is b:", b)
else:
    print("The biggest number is c:", c)'''

'''#11)Check whether a number is positive, negative or zero.
number=int(input("enter the number:"))
if number>0:
    print("position")
elif number<0:
    print("negative")
else:
    print("zero")'''

'''#12) Display grades based on marks:
mark=int(input("enter your mark:"))

if mark>=90 :
    print("A grade")
elif mark>=75:
    print("B grade")
elif mark>=50 :
    print("C grade")
else:
    print("fail")'''

'''#12)Check whether a given character is a vowel or conso

cha=str(input("enter the cha"))

if cha in ("a", "e", "i", "o", "u"):
    print(cha, "the character is a vowel")
else:
    print(cha, "the character is a conso")'''

'''#13) Display the day based on a number (1–7).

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


'''#3) Logical If-Else Questions
	
#14)* Check whether a number is divisible by 5 or 10.

number=int(input("enter the number:"))

if number%5==0:
	print("divisible by 5")
elif number%10==0:
	print("divisible by 10")
else:
	print("not divisible by 5 or 10")'''

'''#15)Check whether a number is between 10 and 50
number=int(input("enter the number"))

if number>=10 and number<=50:
    print("yes")
else:
    print("no")'''

'''#16)Check whether a person is eligible for a job (age 18–35 and qualification is degree)
name=str(input("enter your name:"))
age=int(input("enter your age:"))
degree=str(input("enter your degree:"))

if age>=18 and age<=35:
    print("your are eligible for a job")
elif degree==BSC.CS(AI&DS):
    print("your are eligible for a job")
else:
    print("your are not eligible for a job")'''

'''#17) Check whether a student passed both Mathematics and Science (35 marks or above in both)
math=int(input("enter your mark:"))
science=int(input("enter your mark:"))

if math>=35 and science:
            print("pass in both subject")
else:
    print("fail")'''

'''#18) Check whether a number is a two-digit number.

number=int(input("enter the number:"))

if number>=10:
    print("the number is a tow- digit number")
else:
    print("the number is a tow- digit number")'''

'''#19 Check whether a year is a leap year.
year=int(input("enter the year:"))

if year%4==0:
    print("leap year")
else:
    print("not leap year")'''

'''#20)Check whether a given character is an uppercase or lowercase alphabet
cha=str(input("enter the cha:"))

if cha in ("a", "e", "i", "o", "u",'A','E','I','O','U'):
    print(cha, "the character is a vowel")
else:
    print(cha, "the character is a conso")'''

'''#21)Check whether a person is eligible for a discount (purchase above ₹5,000 or membership available).
purchase=int(input("enter the amount:"))
membership=str(input("membership available?:"))

if purchase>5000 or membership==Yes:
    print("you are eligible for a discount")
else:
    print("you are not eligible for a discount")'''

