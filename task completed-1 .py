#arithmetic operators
'''#1)Get two numbers from the user and perform addition.
a=int(input("enter a number a:"))
b=int(input("enter a number b:"))

print(a+b)'''

'''#2) Find the difference between two numbers.
a=int(input("enter a number a:"))
b=int(input("enter a number b:"))

difference=(a-b)
print("the difference between two numbers is:",difference)'''


'''#3)Calculate the product of two numbers.
a=int(input("enter a number a:"))
b=int(input("enter a number b:"))
print(a*b)'''

'''#4)Divide two numbers and display the quotient.
a=int(input("enter a number a:"))
b=int(input("enter a number b:"))
print(a/b)'''

'''#5)Find the floor division of two numbers.
a=int(input("enter a number a:"))
b=int(input("enter a number b:"))
print(a//b)'''

'''#6)Find the remainder of two numbers
a=int(input("enter a number a:"))
b=int(input("enter a number b:"))
print(a%b)'''


'''#7) Find the square of a number using the power operator
a=int(input("enter a number a:"))
b=int(input("enter a number b:"))
print(a**b)'''

'''#8)Calculate the total and average of 5 subject marks.
tamil=int(input("Enter the tamil mark:" ))
english=int(input("Enter the english mark:" ))
maths=int(input("Enter the maths mark:" ))
science=int(input("Enter the science mark:" ))
social=int(input("Enter the social mark:" ))

Total=tamil+english+maths+science+social
print("Total:",Total)
average=Total/5
print("Average:",average)'''

'''#9)Find the last 2 digit of a number--121793
number=int(input("enter the number:"))
print(number%100)'''

'''#10)Remove the last 3 digit ----157390
number=int(input("enter the number:"))
print(number//1000)'''


'''#11) Assignment Operators
a=10
print(a)'''

'''#12) Assign 100 to a variable and add 50 using `+=`.
a=100
a+=50
print(a)'''

'''#13)Subtract 20 from a balance using `-=`.
a=100
a-=20
print(a)'''

'''#14)Multiply a number by 5 using `*=`.
a=100
a*=5
print(a)'''

'''#15) Divide a number by 2 using `/=`.
a=100
a/=2
print(a)'''

'''#16) Find the remainder using `%=`.
a=100
a%=2
print(a)'''

'''#17)Calculate the square of a number using `**=`.
a=100
a**=2
print(a)'''

'''#3 Comparison Operators
#18)Get two numbers and check whether they are equal.
a=int(input("enter the value:"))
b=int(input("enter the value:"))
print(a==b)'''

'''#19)Check whether two numbers are not equal.
a=int(input("enter the value:"))
b=int(input("enter the value:"))
print(a!=b)'''

'''#20)Find the biggest of two numbers.
a=int(input("enter the value:"))
b=int(input("enter the value:"))
c=a>b
print("a IS a biggest number:",c)
d=a<b
print("b IS a biggest number:",d)'''

'''#21)Check whether a student is eligible for voting (age 18 or above).
name=input("enter your name:")
age=int(input("enter your age"))
print(age>18)'''

'''#22)Check whether a student passed (mark 35 or above).
marks=int(input("enter your mark:"))
print(marks>35)'''

'''#23)Check whether a number is between 1 and 100
number=int(input("enter the number:"))
print(number>=1 and number<=100)'''

'''#4 Logical Operators
#24)Check whether a number is positive and even.
number=int(input("enter the nuber:"))
print(number%2==0 and number>0)'''

'''#25)Check whether a person is eligible for voting (age 18 or above) and has an ID.
age = int(input("Enter age: "))
has_id = int(input(" have ID?:"))

eligible = (age >= 18) and has_id
print("Eligible to vote:", eligible)'''

'''#26) Check whether a student passed in at least one of two subjects.

Pass=35

mark1=int(input("enter the mark1:"))
mark2=int(input("enter the mark2:"))

print("least one of two subjects:",mark1>=35 or mark2>35)'''

'''#27)Check whether a number is between 10 and 50.
number=int(input("enter number:"))
print(number>=10 and number<=50)'''

'''#28)Use `not` to check whether a number is not equal to zero.
number=int(input("enter the number:"))
print(not(number==0))'''

'''#5 membership Operators
29)#Check whether the letter 'a' is present in a name.
name=input("enter the number:")
print("the letter 'a' is present in a name:",'a' in name or 'A' in name )'''

'''#30)Check whether Python is present in a list of programming languages.
name_of_programming_languages=['python','java','c++']
print('python' in name_of_programming_languages,"Python is present in a list of programming languages")'''

'''#31)Check whether a particular number exists in a list
numbers = [10, 25, 30, 45, 50]
target = 30

exists = target in numbers
print(exists)'''

'''#32) Check whether a character is not present in a string.
text="python"
char='b'
print(char not in text)'''

'''#6)Identity Operators
#33)Create two variables with the same value and compare them using `is`
a=10
b=10
print(a is b)'''

'''#34) Create two lists with the same values and check their identity.
list1 = [1, 2, 3]
list2 = [1, 2, 3]

print(list1 == list2)
print(list1 is list2) '''

'''#35) Create two variables referring to the same list and check using `is`.
a=[1,2,3]
b=a
print(a is b)'''


'''#36)* Check whether two variables are not referring to the same object.
a = [1, 2, 3]
b = a          
c = [1, 2, 3]  
print(a is not b)  
print(a is not c)'''

'''#7) Bitwise Operators
#Perform bitwise AND on 10 and 5.
a=10
b=5
print(a & b)

#Perform bitwise OR on 10 and 5.
print(a^b)
#Perform bitwise XOR on 10 and 5.
print(a|b)
# Find the bitwise complement of 5.
x=5
print(~a)'''


