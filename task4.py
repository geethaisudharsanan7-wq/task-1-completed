'''#1) print number from 1 to 20 . if the number is even ,print("even"); other,print("odd")

for i in range(1,21):
   
    if i%2==0:
        print("Even")
    else:
        print("Odd")'''
 
'''#2)print number from 1 to 50. display only numbers divisible by 5
for i in range(1,51):
   
    if i%5==0:
        print("the number divisible by 5",i)
'''    


'''#3) print numbers from 1 to 30.If the number is divisible by 3,print"Fizz";
#otherwise,print the number

for i in range(1,31):
    if i%3==0:
        print("fizz")
    else:
        print(i)'''

'''#4)print number from 1 to 100. display "Multiple of 10" for numbers divisible by 10

for i in range(1,101):
    if i%10==0:
        print("Multiple of 10")
    else:
        print(i)'''

'''#5) get a number from the user and print number from 1 to that number.display whether each number is positive or zero

number=int(input("enter the number:"))

if number<=0:
        print(i,"zero")
        
else:
    for i in range(1,number+1):
          if number==0:
            print(i,"position")'''


'''#6) print numbers from 1 to 20. if the number is greater than 10,print "high"; otherwise,print"low"

for i in range(1,21):
    if i>10:
        print("high")
    else:
        print("low")'''

'''#7) print numbers from 1 to 50.display only odd numbers greater than 20.

for i in range(1,51):
    if i%2!=0 and i>20:
        print("odd",i)
        '''
       
'''#8) print number from 1 to 100.if the number is divisible by both 3 and 5 ,print "divisible by both"
for i in range(1,101):
    if i%3==0 and i%5==0:
        print("divisible by both",i)
    else:
        print("invalid")
'''

'''#9)print numbers from 1 to 31 if the number is even,print its square;otherwise,print its cube

for i in range(1,31):
    if i%2==0:
        print(i**2)
    else:
        print(i**3)'''
'''#10 get a number from the user and calculate the sum of numbr from1 to that number if the sum is greater that 100 print"high sum"; otherwise,print"low sum"
number = int(input("enter the number:"))
total = sum(range(1,n+1))
if total>100:
    print("high sum")
else:
    print("low sum")'''
