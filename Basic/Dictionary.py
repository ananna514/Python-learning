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
