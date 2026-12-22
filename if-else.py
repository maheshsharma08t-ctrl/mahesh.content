"""1 n = int(input())
if(n%2==0):
    print("Even")
else:
    print("Odd")

2 m=input()
t=input()
s=input()
if(m>t and m>s):
     print("m is bigger")
elif(t>m and t>s):
     print("t is biiger") 
elif(s>t and s>m):
     print(" is bigger")

3 year=int(input())
if(year%4==0 and year%100!=0 or year%400==0 ):
   print("leap year")
else:
   print("not a leap year")

4 grade=float(input())
if(grade>= 90):
    print("A") 
elif(grade>= 80):
    print("B")
elif(grade>=70):
    print("C")
elif(grade>=60):
    print("D")
else:
    print("fail")

5 ch=str(input())
if ch in "aeiouAEIOU":
    print("VOWEL")
else:
    print("consonent")

6 m=int(input())
op=input()
t=int(input())
if(op=='+'):
    print(m+t)
elif(op=='-'):
    print(m-t)
elif op == '*':
    print(m * t)
elif op == '/':
    print(m / t)
else:
    print("invaild oprater")

7 n=int(input())
if(n>0):
    print("positive")
elif(n<0):
    print("negative")
else:
    print("zero")

8 username="admin"
password=1234
user=str(input())
pas=int(input())
if(username==user and password==pas):
    print("login successful")
else:
    print("lofin failed")

9 a=int(input())
b=int(input())
c=int(input())
if(a+b>c and a+c>b and b+c>a):
    print("valid triangle")
else:
    print("not a triangle")

10 weight=float(input())
height=float(input())
bmi=weight/(height**2)

if(bmi>=30):
    print("obesity")
elif(25 <= bmi<=29.9):
    print("overweight")
elif(18.5 <= bmi < 24.9):
    print("normal weight")
elif(bmi<=18.4):
    print("under weight")

11 price=int(input())
discount=0
finalprice=0

if(price>1000):
    discount=price*0.10
    price-=discount
    print("finalprice:",price)
elif(price>500 and price < 1000):
   discount=price*0.05
   price-=discount
   print("finalprice:",price)
else:
    print("no discount")

12    month = input("Enter month name: ").lower()

if month == "january" or month == "march" or month == "may" or month == "july" or month == "august" or month == "october" or month == "december":
    print("31 days")

elif month == "april" or month == "june" or month == "september" or month == "november":
    print("30 days")

elif month == "february":
    year = int(input("Enter year: "))

    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print("29 days - leap yrsr")
    else:
        print("28 days")

else:
    print("Invalid month")
    

13 : bank_balance=8000
pin=2208

print(" a. check balance ")
print("b. deposit money ")
print("c. withdraw money ")
print("enter a , b , c")
option=input()
if(option=="a"):
    print("for check balance enter you ATM pin:")
    pasword=int(input())
    if(pasword == pin):
       print("BANK BALANCE:-",bank_balance)
    else:
        print("invalid pin")
elif(option=="b"):
    print("enter pin for deposit money:")
    pasword=int(input())
    if(pasword==pin):
      print("enter deposit amount")
      deposit_money=int(input())
      bank_balance+=deposit_money
      print("BANK BALANCE:",bank_balance)
    else:
        print("invalid pin")

elif(option=="c"):
    print("withdraw money")
    print("enter pin for withdeaw money")
    pasword=int(input())
    if(pasword==pin):
        print("enter your withdrawal amount:")
    else:
        print("invalid pin")    
    withdraw=int(input())
    if(withdraw<=bank_balance):
        bank_balance-=withdraw
        print("NEW BANK BALANCE:",bank_balance)
    else:
        print("BANK BALANCE IS SHORT")

14 age=int(input())
if(0<age<1):
    print("infant")
elif(2<=age<4):
    print("toddler")
elif(5<=age<12):
    print("child")
elif(13<=age<19):
    print("teenager")
elif(20<=age<59):
    print("adult")
else:
    print("senior")

15 print("enter number between 1 to 7 :")
number=int(input())
if(number==1):
    print("monday")
elif(number==2):
     print("tuesday")
elif(number==3):
    print("wednesday")
elif(number==4):
    print("thursday")      
elif(number==5):
    print("friday")
elif(number==6):
    print("saturday")
elif(number==7):
    print("sunday")

#INTERNET SPEED
speed=int(input())
if(speed<1):
    print("very slow")
elif(1<=speed<10):
    print("slow")
elif(10<=speed<50):
    print("average")
elif(50<=speed<100):
    print("fast")
else:
    print("very fast")"""


   





























