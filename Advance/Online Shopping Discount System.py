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
