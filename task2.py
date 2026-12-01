# Task 2: Employee Management System
# Level: Basic
# Concepts: Instance methods, class methods, static methods, class variables.
# Requirements
# 6. Create an Employee class with employee name, ID and salary.
# 7. Define a class variable company_name.
# 8. Create an instance method to display employee details.
# 9. Create a class method to update the company name.
# 10. Create a static method to validate that a salary is greater than zero.
# 11. Create multiple Employee objects and test all three method types.



class Employee:
    Company_name="Sculptsoft"
    def __init__(self,emp_name,emp_id,salary):
        self.emp_name=emp_name
        self.emp_id=emp_id
        self.salary=salary
    def display(self):
        return f"Employee details {self.emp_id}\n=====================\nCompany:{self.Company_name}\n Name:{self.emp_name}\n Salary:{self.salary}"
    @classmethod
    def update_company(cls,comp_name):
        cls.Company_name=comp_name
    @staticmethod
    def check_salary(salary):
        if salary>0:
            return True
        else:
            return False

e1=Employee("Ram",1,9000)
e2=Employee("Keshav Jha",2,0)
e3=Employee("Samay Raina",3,7000)
print(e1.display())
e2.update_company("Sculptsoft pvt ltd")
print(e2.display())
print(e3.display())
print(e2.check_salary(0))