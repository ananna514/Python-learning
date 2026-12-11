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
