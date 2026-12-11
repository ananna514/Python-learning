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
