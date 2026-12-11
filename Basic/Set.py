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
