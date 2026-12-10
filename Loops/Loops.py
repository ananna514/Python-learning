for i in range(1,21):
    print(i)


for i in range(2,51,2):
    print(i)


for i in range(1,31,2):
    print(i)


n=int(input("enter a number:"))
for i in range(1,11):
    print(f"{n} x {i} = {n*i}")


total=0
for i in range(1,101):
    total += i
print("the sum of all natural numbers:", total)


for i in range(20,1,-1):
    print(i)


for i in range(1,16):
    print(i**2)


text=input("enter a string")

for x in text:
    print(x)


total=0
for i in range(2,101,2):
    total += i
    print(total)


num = int(input("Enter a positive integer: "))

factorial = 1

for i in range(1, num + 1):
    factorial *= i

print("Factorial:", factorial)


text = input("Enter a string: ")

count = 0

for char in text:
    if char.lower() in "aeiou":
        count += 1

print("Number of vowels:", count)


numbers = [12, 45, 7, 89, 34, 67, 23]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)


numbers = [10, -5, 0, 20, -8, 0, 15]

positive = 0
negative = 0
zeros = 0

for num in numbers:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zeros += 1

print("Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zeros:", zeros)


numbers = [10, 20, 30, 40, 50]

total = 0

for num in numbers:
    total += num

average = total / len(numbers)

print("Average:", average)


text = input("Enter a string: ")
char = input("Enter a character to count: ")

count = 0

for i in text:
    if i == char:
        count += 1

print("Character appears:", count, "times")


for num in range(2, 101):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num)


n = int(input("Enter the number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b


list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

for num in list1:
    if num in list2:
        print(num)


n = int(input("Enter a number: "))

for i in range(1, n + 1):
    print("*" * i)


for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()


num = input("Enter a positive integer: ")

total = 0

for digit in num:
    total += int(digit)

print("Sum of digits:", total)
