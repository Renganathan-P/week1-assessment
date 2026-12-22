
import csv

def bonus(salary, rate=0.1, *extras, **options):
    total = salary * rate + sum(extras)

    if "cap" in options:
        total = min(total, options["cap"])

    return total

class InvalidSalaryError(Exception):
    pass

class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"{self.name} - {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"{self.name} - Team size: {self.team_size}"

with open("../data/employees.csv", "r") as file:
    employees = list(csv.DictReader(file))

above_50000 = [
    emp["name"] for emp in employees
    if int(emp["salary"]) > 50000
]
print("Above 50000:", above_50000)

raised = list(
    map(lambda emp: int(emp["salary"]) * 1.10, employees)
)
print("10% Raise:", raised)

chennai = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)
print("Chennai:", [emp["name"] for emp in chennai])

print("Bonus:", bonus(50000, 0.1, 1000, 2000, cap=7000))

employee = Employee("Arun", 30000)
print("Annual Salary:", employee.annual_salary())

manager = Manager("Priya", 80000, 5)
print("Manager:", manager.get_details())

try:
    test = Employee("Test", -500)
except InvalidSalaryError as error:
    print("Error:", error)
finally:
    print("Transaction finished")

salaries = [30000, 0, 45000, 90000, 60000]

for salary in salaries:
    if salary == 0:
        continue

    if salary > 85000:
        break

    print("Processing salary:", salary)
