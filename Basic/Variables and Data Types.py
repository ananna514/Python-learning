name= "Karim"
age= 28
course_name= "Applied AI"
print(name, type(name))
print(age, type(age))
print(course_name, type(course_name))


product_name= "potato"
price= 80
quantity= 2
print("Product name:", product_name)
print("Price:", price, "taka")
print("Quantity:", quantity, "kg")


a= 50
b= 20.5
name= "Rob"
is_employed= True
print(a, type(a))
print(b, type(b))
print(name, type(name))
print(is_employed, type(is_employed))


balance= 1000
balance += 500
print(balance)

balance -= 200
print(balance)

balance *= 2
print(balance)


price= int(input("item's price:"))
quantity= int(input("item's quantity:"))

total= price * quantity
print("Total bill:" , total)


a= int(input("enter 1st number:"))
b= int(input("enter 2nd number:"))

print("sum:" , a + b)
print("difference:" , a - b)
print("product:" , a * b)
print("division:" , a / b)
print("floor division:" , a // b)
print("remainder:" , a % b)
print("exponentiation:" , a ** b)


bangla= int(input("bangla's mark:"))
english= int(input("english's mark:"))
math= int(input("math's mark:"))

total= bangla + english + math
average= total / 3

print("the total:" , total)
print("Average:" , average)


amount= int(input("total purchase amount:"))

discount= amount * 10 / 100
bill= amount - discount

print("Discount:" , discount)
print("Total_bill:" , bill)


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


a=int(input("enter 1st number:"))
b=int(input("enter 2nd number:"))

print(a +b)  

a=(input("enter 1st number:"))
b=(input("enter 2nd number:"))

print(a +b)  


price=float(input("enter product price:"))

tax= price * 15 / 100
final_price= price + tax

print(final_price)


value= "250"

integer_value=int(value)
float_value=float(value)

print(integer_value , type(integer_value))

print(float_value , type(float_value))


print(bool(0))
print(bool(1))   
print(bool(""))     
print(bool("Python")) 
print(bool(None))   


age= "27"
monthly_income= "15000"

user_age= int(age)
monthly_income= float(monthly_income)

annual_income= monthly_income * 12
print(annual_income)
