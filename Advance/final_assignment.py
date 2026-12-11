name = input("enter a customer name:")
units = float(input("enter consumed units:"))

if units <= 0 :  print("invalid units")
else:
    if units <= 100:  bill= units * 5
    elif units <= 200:  bill= (100 * 5) + (units - 100) * 7
    elif units <= 300:  bill= (100 * 5) + (100 * 7) + (units - 200) * 8
    else:    bill= (100 * 5) + (100 * 7) + (100 * 8) + (units - 300) * 10

    total_bill = bill + 100

    print("Customer name:" , name)
    print("Consumed units:" , units)
    print("Total bill:" , total_bill)



amount = float(input("enter purchase amount:"))

if amount < 0:
    print("Invalid purchase amount")
else:
    if amount < 1000:
        discount = 0
    elif amount < 5000:
        discount = amount * 5 / 100
    elif amount < 10000:
        discount = amount * 10 / 100
    else:
        discount = amount * 15 / 100

    after_discount = amount - discount

    if after_discount < 3000:
        delivery_charge = 100
    else:
        delivery_charge = 0

    final_amount = after_discount + delivery_charge
    print("Final Payable Amount: Tk.", final_amount)



balance = 20000

while True:
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    option = input("Enter your option:")

    if option == "1":
        print("Current Balance: Tk.", balance)

    elif option == "2":
        d_amount = float(input("enter deposit amount:"))

        if d_amount > 0:
            balance += d_amount
            print("Deposit successful!")
            print("New Balance: Tk.", balance)
        else:
            print("Invalid deposit amount")

    elif option == "3":
        w_amount = float(input("Enter withdrawal amount:"))

        if w_amount <= 0:
            print("Invalid withdrawal amount")
        elif w_amount > balance:
            print("Insufficient balance")
        else:
            balance -= w_amount
            print("Withdrawal successful!")
            print("Remaining Balance: Tk.", balance)

    elif option == "4":
        print("Exit")
        break

    else:
        print("Invalid option. Please try again.")



name = input("Enter employee name:")

present = 0
absent = 0

for day in range(1, 8):
    status = input(f"Enter attendance for day {day} (P/A):").upper()

    while status != "P" and status != "A":
        print("Invalid input")
        status = input(f"Enter attendance for day {day} (P/A):").upper()

    if status == "P":
        present += 1
    else:
        absent += 1

percentage = (present / 7) * 100

print("Employee Name:", name)
print("Present Days:", present)
print("Absent Days:", absent)
print("Attendance Percentage:", round(percentage, 2), "%")

if percentage >= 90:
    print("Eligible for attendance bonus.")
else:
    print("Not eligible for attendance bonus.")



menu = {
    "Burger": 250,
    "Pizza": 500,
    "Pasta": 300,
    "Coffee": 120,
    "Sandwich": 180
}

def display_menu():

    for item, price in menu.items():
        print(item, ": Tk.", price)

def calculate_bill(order):
    subtotal = 0

    for item, quantity in order.items():
        price = menu[item]
        total = price * quantity
        subtotal += total

        print(item, "x", quantity, "=", total)

    if subtotal > 1000:
        discount = subtotal * 0.10
    else:
        discount = 0

    after_discount = subtotal - discount
    vat = after_discount * 0.05
    final_bill = after_discount + vat

    print("Subtotal: Tk.", subtotal)
    print("Discount: Tk.", discount)
    print("VAT (5%): Tk.", vat)
    print("Final Bill: Tk.", final_bill)

order = {}
display_menu()

while True:
    item = input("Enter item name (or 'done' to finish): ").title()

    if item == "Done":
        break

    if item not in menu:
        print("Invalid item!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity")
        continue

    order[item] = order.get(item, 0) + quantity

if order:
    calculate_bill(order)
else:
    print("No items ordered")



class Book:
    def __init__(self, Book_ID, title, author):
        self.Book_ID = Book_ID
        self.title = title
        self.author = author
        self.available = True

class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        if book.Book_ID in self.books:
            print("Book ID already exists")
        else:
            self.books[book.Book_ID] = book
            print("Book added successfully")

    def display_books(self):

        for book in self.books.values():
            print("Book ID:", book.Book_ID)
            print("Title:", book.title)
            print("Author:", book.author)
            print("Available:", book.available)
            
    def borrow_book(self, Book_ID):
        if Book_ID not in self.books:
            print("Book not found")

        elif self.books[Book_ID].available:
            self.books[Book_ID].available = False
            print("Book borrowed successfully")

        else:
            print("Book is already borrowed")

    def return_book(self, Book_ID):
        if Book_ID not in self.books:
            print("Book not found")

        elif not self.books[Book_ID].available:
            self.books[Book_ID].available = True
            print("Book returned successfully")

        else:
            print("This book was not borrowed")

library = Library()

book1 = Book(101, "Namaal", "Nemrah Ahmed")
book2 = Book(102, "Peer e Kameel", "Umera Ahmed")
book3 = Book(103, "Himu", "Humayun Ahmed")
book4 = Book(104, "Devdas", "Sharatchandra")
book5 = Book(105, "Jannat ke Patte", "Nemrah Ahmed")

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
library.add_book(book4)
library.add_book(book5)

library.display_books()

library.borrow_book(101)
library.borrow_book(101)

library.return_book(101)
library.return_book(102)

library.display_books()


class Employee:
    def __init__(self, emp_ID, name, basic_salary, allowance, deduction):
        self.emp_ID = emp_ID
        self.name = name
        self.basic_salary = basic_salary
        self.allowance = allowance
        self.deduction = deduction

    def gross_salary(self):
        return self.basic_salary + self.allowance

    def net_salary(self):
        return self.gross_salary() - self.deduction

    def display_details(self):
        print("Employee ID:", self.emp_ID)
        print("Employee Name:", self.name)
        print("Basic Salary:", self.basic_salary)
        print("Allowance:", self.allowance)
        print("Deduction:", self.deduction)
        print("Gross Salary:", self.gross_salary())
        print("Net Salary:", self.net_salary())

emp1 = Employee(101, "Ruhi", 50000, 5000, 3000)
emp2 = Employee(102, "Kaif", 40000, 6000, 2000)
emp3 = Employee(103, "Hasan", 35000, 7000, 1000)

employees = [emp1, emp2, emp3]

highest_employee = employees[0]

for emp in employees:
    if emp.net_salary() > highest_employee.net_salary():
        highest_employee = emp

print("Employee Name:", highest_employee.name)
print("Net Salary:", highest_employee.net_salary())



inventory = {}

def add_product():
    product_ID = input("Enter product ID: ")

    if product_ID in inventory:
        print("Product ID already exists")
        return

    name = input("Enter product name: ")
    price = float(input("Enter unit price: "))
    quantity = int(input("Enter quantity: "))

    if price < 0 or quantity < 0:
        print("Invalid price or quantity")
        return

    inventory[product_ID] = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    print("Product added successfully")


def update_quantity():
    product_ID = input("Enter product ID: ")

    if product_ID in inventory:
        quantity = int(input("Enter new quantity: "))

        if quantity < 0:
            print("Invalid quantity!")
        else:
            inventory[product_ID]["quantity"] = quantity
            print("Quantity updated successfully")

    else:
        print("Product not found")

def search_product():
    product_ID = input("Enter product ID: ")

    if product_ID in inventory:
        print("Product Found")
        print("Product Name:", inventory[product_ID]["name"])
        print("Unit Price:", inventory[product_ID]["price"])
        print("Quantity:", inventory[product_ID]["quantity"])

    else:
        print("Product not found")

def display_products():
    
    for product_ID, details in inventory.items():
        print("Product ID:", product_ID)
        print("Name:", details["name"])
        print("Price:", details["price"])
        print("Quantity:", details["quantity"])
        
def low_stock_products():
    
    found = False

    for product_ID, details in inventory.items():
        if details["quantity"] < 5:
            print(details["name"], "- Quantity:", details["quantity"])
            found = True

    if not found:
        print("No low stock products")

def total_inventory_value():
    total = 0

    for details in inventory.values():
        total += details["price"] * details["quantity"]

    print("Total Inventory Value: Tk.", total)


while True:

    print("1. Add Product")
    print("2. Update Quantity")
    print("3. Search Product")
    print("4. Display All Products")
    print("5. Show Low Stock Products")
    print("6. Calculate Inventory Value")
    print("7. Exit")

    option = input("Enter your option: ")

    if option == "1":
        add_product()

    elif option == "2":
        update_quantity()

    elif option == "3":
        search_product()

    elif option == "4":
        display_products()

    elif option == "5":
        low_stock_products()

    elif option== "6":
        total_inventory_value()

    elif option == "7":
        print("Exit")
        break

    else:
        print("Invalid option")


