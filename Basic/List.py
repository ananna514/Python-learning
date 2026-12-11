languages = ["Python","Java","C","C++","JavaScript"]
print(languages)

print(languages[0])
print(languages[-1])

print(languages[1])
print(languages[3])

print(len(languages))


numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print(numbers[:4])

print(numbers[-3:])

print(numbers[2:6])

print(numbers[::-1])


fruits=["Banana","Apple","Mango","Orange","Melon"]

fruits[1]="Mango"
fruits.append("Orange")
fruits.insert(1,"Pineapple")
fruits.remove("Apple")
print(fruits)


numbers = [15, 25, 35, 45, 55]

numbers.append(65)
numbers.extend([75, 85])
numbers.pop()
print(max(numbers))
print(min(numbers))
print(sum(numbers))



numbers = [10, 20, 30, 20, 40, 20, 50]

print(numbers.count(20))
print(numbers.index(40))
print(60 in numbers)
print(30 in numbers)


numbers = [45, 12, 78, 23, 56, 9]

copied_list= numbers.copy()

numbers.sort()
print(numbers)

numbers.sort(reverse=True)
print(numbers)
copied_list.reverse()
print(copied_list)


list1 = [10, 20, 30]
list2 = [40, 50, 60]

list3= list1 + list2
print(list3)
print(list1 * 3)
print(50 in list3)
print(list3[1:5])


numbers = [10, 20, 10, 30, 20, 40, 30, 50]

unique_numbers=list(set(numbers))
print(unique_numbers)


marks= [70,90,85,62,98]
total_mark =70 + 90 + 85 + 62 + 98
average_mark= total_mark / 5

print(max(marks))
print(min(marks))
print(total_mark)
print(average_mark)
print(100 in marks)
