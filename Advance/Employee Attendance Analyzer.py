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
