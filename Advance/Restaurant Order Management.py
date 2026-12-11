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
