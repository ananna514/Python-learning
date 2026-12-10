class Student:
    def __init__(self,student_name,student_id,department,cgpa):
        self.student_name = student_name
        self.student_id = student_id
        self.department = department
        self.cgpa=cgpa

    def display_info(self):
        print("Student_name", self.student_name)
        print("Student_id", self.student_id)
        print("Department",self.department)
        print("Cgpa",self.cgpa)

student1= Student("Zoha",1001,"EEE", 3.75)
student2= Student("Rumi",1002,"CSE",3.25)
student3= Student("Yuvi",1003,"Robotics",3.50)

student1.display_info()  
student2.display_info()
student3.display_info()      


class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful")
        else:
            print("Invalid deposit amount")

    def withdraw(self,amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def check_balance(self):
        print("Current Balance:", self.balance)


account1 = BankAccount("Ruhi", 12345, 55000)

account1.deposit(30000)
account1.withdraw(15000)
account1.check_balance()


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

    def calculate_perimeter(self):
        return 2 * (self.length + self.width)

    def display_details(self):
        print("Length:", self.length)
        print("Width:", self.width)
        print("Area:", self.calculate_area())
        print("Perimeter:", self.calculate_perimeter())
        
rectangle1 = Rectangle(12, 10)
rectangle2 = Rectangle(8, 4)
rectangle3 = Rectangle(9, 6)

rectangle1.display_details()
rectangle2.display_details()
rectangle3.display_details()


class Employee:
    def __init__(self, employee_name, employee_id, salary, designation):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.salary = salary
        self.designation = designation

    def display_details(self):
        print("Employee Name:", self.employee_name)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)
        print("Designation:", self.designation)

    def calculate_annual_salary(self):
        return self.salary * 12

    def apply_increment(self, percentage):
        increment = self.salary * percentage / 100
        self.salary += increment

employee1 = Employee("Sadik", 101, 60000, "Manager")

employee1.display_details()

annual_salary = employee1.calculate_annual_salary()
print("Annual Salary:", annual_salary)

employee1.apply_increment(10)

print("After Salary Increment:")
employee1.display_details()


class Wallet:
    def __init__(self, balance):
        self.__balance = balance

    def add_money(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Money added successfully")
        else:
            print("Invalid amount")

    def spend_money(self, amount):
        if amount <= 0:
            print("Invalid spending amount")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Money spent successfully")
        else:
            print("Insufficient balance")

    def display_balance(self):
        print("Current Wallet Balance:", self.__balance)

wallet1 = Wallet(25000)
wallet1.add_money(10000)
wallet1.spend_money(7000)

wallet1.display_balance()


class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)

    def start_engine(self):
        print("Engine started")

class Car(Vehicle):
    def __init__(self, brand, model, year, fuel_type):
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type

    def drive_car(self):
        print("Car is driving")
        print("Fuel Type:", self.fuel_type)

class Bike(Vehicle):
    def __init__(self, brand, model, year, engine_cc):
        super().__init__(brand, model, year)
        self.engine_cc = engine_cc

    def ride_bike(self):
        print("Bike is running")
        print("Engine CC:", self.engine_cc)

class Truck(Vehicle):
    def __init__(self, brand, model, year, load_capacity):
        super().__init__(brand, model, year)
        self.load_capacity = load_capacity

    def transport_load(self):
        print("Truck is transporting goods")
        print("Load Capacity:", self.load_capacity)

car1 = Car("Toyota", "Corolla", 2024, "Petrol")
bike1 = Bike("Yamaha", "R15", 2023, 155)
truck1 = Truck("Volvo", "FH", 2022, "20 Tons")

car1.display_info()
car1.start_engine()
car1.drive_car()

bike1.display_info()
bike1.start_engine()
bike1.ride_bike()

truck1.display_info()
truck1.start_engine()
truck1.transport_load()


class Person:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Address:", self.address)

class Student(Person):
    def __init__(self, name, age, address, student_id, department):
        super().__init__(name, age, address)
        self.student_id = student_id
        self.department = department

    def display_student_info(self):
        self.display_info()
        print("Student ID:", self.student_id)
        print("Department:", self.department)

class Teacher(Person):
    def __init__(self, name, age, address, employee_id, subject, salary):
        super().__init__(name, age, address)
        self.employee_id = employee_id
        self.subject = subject
        self.salary = salary

    def display_teacher_info(self):
        self.display_info()
        print("Employee ID:", self.employee_id)
        print("Subject:", self.subject)
        print("Salary:", self.salary)

student1 = Student("Tanya", 22, "Dhaka", 101, "CSE")
teacher1 = Teacher("Kamal", 45, "Chittagong", 501, "Python", 50000)

student1.display_student_info()
teacher1.display_teacher_info()


class Book:
    def __init__(self, title, author, ISBN, availability):
        self.title = title
        self.author = author
        self.ISBN = ISBN
        self.availability = availability

    def borrow_book(self):
        if self.availability == True:
            self.availability = False
            print("Book borrowed successfully")
        else:
            print("Book is already borrowed")

    def return_book(self):
        if self.availability == False:
            self.availability = True
            print("Book returned successfully")
        else:
            print("Book is already available")

    def display_book_info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("ISBN:", self.ISBN)
        print("Availability:", self.availability)

book1 = Book("Peer e Kamil", "Umera Ahmed", "123456", True)

book1.display_book_info()
book1.borrow_book()
book1.borrow_book()
book1.return_book()
book1.display_book_info()



