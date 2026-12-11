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
