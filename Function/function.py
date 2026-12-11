def greet():
    print("Welcome to Python Programming!")

greet()


def greet_user(name):
    print("Welcome", name)

greet_user("Ananna")


def add(a, b):
    result = a + b
    return result

answer = add(10, 20)
print(answer)


def square(number):
    result = number ** 2
    return result

answer = square(5)
print(answer)


def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

check_even_odd(7)
print(check_even_odd(7))


def find_max(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

answer = find_max(10, 25, 15)
print(answer)


def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

answer = celsius_to_fahrenheit(30)
print(answer)


def calculate_area(length, width):
    area = length * width
    return area

answer = calculate_area(10, 5)
print(answer)


def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

answer = factorial(5)
print(answer)


def multiplication_table(number):
    for i in range(1, 11):
        print(number, "x", i, "=", number * i)

multiplication_table(5)


def is_prime(number):
    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True

answer = is_prime(7)
print(answer)


def count_vowels(text):
    count = 0
    for char in text:
        if char.lower() in "aeiou":
            count += 1
    return count

answer = count_vowels("Hello World")
print(answer)


def sum_of_digits(number):
    total = 0
    for digit in str(number):
        total += int(digit)
    return total

answer = sum_of_digits(1234)
print(answer)


def is_palindrome(text):
    if text == text[::-1]:
        return True
    else:
        return False

print(is_palindrome("madam"))


def print_even_numbers(start, end):
    for num in range(start, end + 1):
        if num % 2 == 0:
            print(num)

print_even_numbers(1, 10)


def calculate_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(calculate_sum([10, 20, 30, 40]))


def find_largest(numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest

print(find_largest([10, 25, 15, 40, 30]))


def remove_duplicates(items):
    new_list = []
    for item in items:
        if item not in new_list:
            new_list.append(item)
    return new_list

print(remove_duplicates([10, 20, 10, 30, 20, 40]))


def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return average

print(calculate_average([80, 90, 70, 60]))


def count_words(sentence):
    words = sentence.split()
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    return word_count

print(count_words("apple banana apple mango banana apple"))


def greet(name="Student"):
    print("Hello", name)

greet("Rahim")
greet()


def calculate_interest(principal, rate, time=1):
    interest = (principal * rate * time) / 100
    return interest

print(calculate_interest(10000, 5, 2))


def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(add_numbers(10, 20, 30))
print(add_numbers(5, 10, 15, 20, 25))


def student_info(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

student_info(name="Rahim", age=22, department="AI")

square = lambda x: x * x

print(square(5))

cube = lambda x: x * x * x

print(cube(3))

is_even = lambda x: x % 2 == 0

print(is_even(4))

larger = lambda a, b: a if a > b else b

print(larger(10, 20))

