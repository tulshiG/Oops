# Task 1: Student Management System
# Level: Basic
# Concepts: Classes, objects, attributes, methods, constructor (__init__), instance variables, self.
# Requirements
# 1. Create a Student class with name, age, roll_number and marks.
# 2. Initialize all attributes using __init__().
# 3. Create display_details() to display student information.
# 4. Create calculate_grade() to return a grade based on marks.
# 5. Create at least three Student objects and display their details and grades.

class Student:
    def __init__(self,name,age,roll_number,marks):
        self.name=name
        self.age=age
        self.roll_number=roll_number
        self.marks=marks
    def display(self):
        print(f"name={self.name} \n age={self.age} \n roll-number {self.roll_number} \n marks= {self.marks}")
    def calculate_grade(self):
        if self.marks>=60:
            return "A"
        elif self.marks>=40:
            return "B"
        else:
            return "Fail"
s1=Student("Riya",20,1,70)
s2=Student("Siya",19,2,56)
s3=Student("Niya",21,3,35)
s1.display()
print(f"Student1 grade  '{s1.calculate_grade()}'")
s2.display()
print(f"Student2 grade '{s2.calculate_grade()}'")
s3.display()
print(f"Student3 grade '{s2.calculate_grade()}'")