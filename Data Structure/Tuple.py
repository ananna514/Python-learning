countries= ("Korea","China","USA","UK","Canada")

print(countries[0])
print(countries[-1])
print(countries[:3])
print(len(countries))


numbers = (10, 20, 30, 20, 40, 20, 50)

print(numbers.count(20))
print(numbers.index(40))
print(60 in numbers)
print(max(numbers))
print(min(numbers))


t1 = (1, 2, 3)
t2 = (4, 5, 6)
t3 = t1 + t2

print(t3)
print(t1 * 2)
print(t3[-4:])


student = ("Rahim", 22, "CSE", 3.75)
(name,age,department,cgpa) = student
print(name)
print(age)
print(department)
print(cgpa)


numbers = (10, 20, 30, 40, 50)

numbers_list = list(numbers)
numbers_list[2]=35
numbers=tuple(numbers_list)
print(numbers)


a = 10
b = 20
a,b=b,a
print(a , b)


numbers=[10,20,30,40,50]
print(type(numbers))
numbers_tuple=tuple(numbers)
print(type(numbers_tuple))
numbers_list=list(numbers_tuple)
print(type(numbers_list))
