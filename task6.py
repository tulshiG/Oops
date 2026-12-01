# Task 6: Employee Payroll System
# Level: Advanced
# Concepts: Abstract classes, interface-like contracts, abc module, abstraction, polymorphism.
# Requirements
# 28. Create an abstract Employee class using the abc module.
# 29. Declare calculate_salary() as an abstract method.
# 30. Add a concrete display_details() method.
# 31. Create FullTimeEmployee and PartTimeEmployee subclasses.
# 32. Implement calculate_salary() differently in each subclass.
# 33. Verify that an Employee object cannot be instantiated directly.
from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self,emp_name,emp_id):
        self.emp_name = emp_name
        self.emp_id = emp_id
    @abstractmethod
    def calculate_salary(self):
        pass
    def display_detail(self):
        return f"======\nEmployee Name: {self.emp_name}\nEmployee ID: {self.emp_id}"
class FullTimeEmployee(Employee):
    def __init__(self,emp_name,emp_id,monthly_salary,holiday):
        super().__init__(emp_name,emp_id)
        self.monthly_salary = monthly_salary
        self.holiday = holiday

    def calculate_salary(self):
        #assuming 30 days
        salary = self.monthly_salary-((self.monthly_salary/30)*self.holiday)
        return salary
class PartTimeEmployee(Employee):
    def __init__(self,emp_name,emp_id,hr_rate,hr_work):
        super().__init__(emp_name,emp_id)
        self.hr_rate = hr_rate
        self.hr_work = hr_work

    def calculate_salary(self):
        salary = self.hr_rate*self.hr_work
        return salary
try:
  emp = Employee("Test", 999)
except TypeError as e:
  print(f"Error: {e}\n")
fulltime = FullTimeEmployee("Ram",100,30000,4)
print(fulltime.display_detail())
print("Salary: $",fulltime.calculate_salary())
parttime = PartTimeEmployee("Shayam",201,32,5)
print(parttime.display_detail())
print("Salary: $",parttime.calculate_salary())