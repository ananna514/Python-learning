sentence= input("enter sentence")
size= len(sentence)
print("length" , size)
print("first character:" , sentence[0])
print("last character:", sentence[-1])
print("number of spaces:" , sentence.count(" "))

a= input("enter string")

print(a.upper())
print(a.lower())
print(a.title())
print(a.capitalize())


a= input("enter sentence:")
b= a.replace("Python" , "Programming")

print(b)


a= input("  enter user's full name  ")
a= (a.strip())
a= (a.lower())
a=(a.replace(" ", "_"))

print(a)


a= input("enter string")
b= input("enter character")

c= a.lower().count(b.lower())
print(c)


a = int(input("enter a number:"))

if a > 0 : print("positive")

elif a < 0 : print("negative")

else : print("zero")


b = int(input("B:"))

print("even") if b % 2 == 0 else print("odd")


age = int(input("Age:"))
voting_age = 18

print("eligible to vote") if age >= 18 else print("not eligible to vote")


a = int(input("enter 1st"))
b = int(input("enter 2nd"))
c = int(input("enter 3rd"))

if a > b  and a > c : print("the largest number" , a)

elif b > a and b > c : print("the largest number" , b)

else : print("the largest number" , c)


marks=int(input("enter student's mark:"))

if marks < 0 :
     print("invalid marks")
elif marks > 100 :
     print("invalid marks")
elif marks >= 80 : 
     print("A+")
elif marks >= 70:
     print("A")
elif marks >= 60:
     print("A-")
elif marks >= 50:
     print("B")
elif marks >= 40:
     print("C")
else:
     print("F")


a = int(input("enter a year:"))

if a % 400 == 0:
    print("leap year")
elif a % 100 != 0:
     print("not a leap year")
elif a % 4 == 0:
    print("leap year")
else:
     print("not a leap year")


user_name = "admin"
pass_word = "123abc"

username= input("enter user_name")
password= input("enter pass_word")

if  user_name ==  username and pass_word == password:
     print("Login successful")
else: 
     print("Invalid credentials")


a= int(input("enter 1st side length"))
b= int(input("enter 2nd side length"))
c= int(input("enter 3rd side length"))

if a <= 0 or b <= 0 or c <= 0:  print("invalid side lengths")
elif a + b > c and a + c > b and b + c > a:
     if a == b == c:    print("equilateral")
     elif a == b or a == c or b == c:   print("isosceles")
     else:  print("scalene")
else:   print("invalid triangle")

 
age = int(input("Age"))

if age < 0: print("negative age")
elif age < 5:   print("Free")
elif age >= 5 and age <= 12:    print("Tk 100")
elif age >= 13 and age <= 59:   print("Tk 200")
else: print("Tk 100")


name=input("user name:")
age= input("Age:")
city=input("City:")
language=input("favourite programming languange:")

print=("user name:" , name)
print=("Age:" , age)
print=("City:" , city)
print=("favourite programming languange:" , language)


length=int(input("the length of a rectangle:"))
width=int(input("the width of a rectangle:"))

area= length * width
perimeter= 2 * (length + width)
print(area)
print(perimeter)

