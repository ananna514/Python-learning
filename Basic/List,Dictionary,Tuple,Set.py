languages = ["Python","Java","C","C++","JavaScript"]
print(languages)

print(languages[0])
print(languages[-1])

print(languages[1])
print(languages[3])

print(len(languages))


numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print(numbers[:4])

print(numbers[-3:])

print(numbers[2:6])

print(numbers[::-1])


fruits=["Banana","Apple","Mango","Orange","Melon"]

fruits[1]="Mango"
fruits.append("Orange")
fruits.insert(1,"Pineapple")
fruits.remove("Apple")
print(fruits)


numbers = [15, 25, 35, 45, 55]

numbers.append(65)
numbers.extend([75, 85])
numbers.pop()
print(max(numbers))
print(min(numbers))
print(sum(numbers))



numbers = [10, 20, 30, 20, 40, 20, 50]

print(numbers.count(20))
print(numbers.index(40))
print(60 in numbers)
print(30 in numbers)


numbers = [45, 12, 78, 23, 56, 9]

copied_list= numbers.copy()

numbers.sort()
print(numbers)

numbers.sort(reverse=True)
print(numbers)
copied_list.reverse()
print(copied_list)


list1 = [10, 20, 30]
list2 = [40, 50, 60]

list3= list1 + list2
print(list3)
print(list1 * 3)
print(50 in list3)
print(list3[1:5])


numbers = [10, 20, 10, 30, 20, 40, 30, 50]

unique_numbers=list(set(numbers))
print(unique_numbers)


marks= [70,90,85,62,98]
total_mark =70 + 90 + 85 + 62 + 98
average_mark= total_mark / 5

print(max(marks))
print(min(marks))
print(total_mark)
print(average_mark)
print(100 in marks)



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


student ={
    "Name": "Rahim",
    "Age": 21,
    "Department": "CSE",
    "CGPA": 3.75
}
print(student["Name"])
print(student[ "Age"])
print(student["Department"])
print(student["CGPA"])


student = {
    "name": "Rahim", 
    "age": 21, 
    "department": "CSE"
    }

student["cgpa"] = 3.75
student.update({"age": 22})
student["department"] = "AI"
student.pop("cgpa")
print(student)


student = {
    "name": "Karim", 
    "age": 23, 
    "department": "EEE"
    }
print(student.keys())
print(student.values())
print(student.items())


products={
    "Tv": 60000,
    "Laptop": 80000,
    "Mobile": 40000,
    "Tablet": 50000,
    "Printer": 10000
}
if "Laptop" in products:
    print(products["Laptop"])
else:
    print("Product not found")


dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}
dict3 = dict1 | dict2
dict3["e"]= 50
print(dict3)


students = {
    "student1": {
        "name": "Rahim",
        "marks": 85
        },
    "student2": {
        "name": "Karim",
        "marks": 90
        },
    "student3": {
        "name": "Sakib",
        "marks": 78
        }}
print("Rahim's marks:", students["student1"]["marks"])
print("Karim's name:", students["student2"]["name"])
print("Sakib's marks:", students["student3"]["marks"])
print("The complete information for student2:", students["student2"])



keys = ["name", "age", "department"]
values = ["Rahim", 22, "CSE"]
dictionary= dict(zip(keys, values))
print(dictionary)


products={
    "Laptop": 50000,
    "Tv":  80000,
    "Tablet": 30000
}

increase = 10 / 100 
increased_price= 1 + increase 

products["Laptop"]= products["Laptop"] * increased_price
products["Tv"]= products["Tv"] * increased_price
products["Tablet"]= products["Tablet"] * increased_price
print(products)


numbers=[10, 20, 30, 20, 40, 10, 50]

print(set(numbers))
print(len(set(numbers)))


numbers = {10, 20, 30, 40, 50}

numbers.add(60)
numbers.update({70})
numbers.remove(30)
numbers.discard(100)
print("final_set:" , numbers)


A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print(A | B)
print(A & B)
print(A - B)
print(B - A)


names = ["Rahim", "Karim", "Rahim", "Sakib", "Karim", "Nila"]

names1= list(set(names))
print(names1)