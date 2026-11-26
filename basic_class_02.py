class Employee:
  def __init__(self, id, name, age, department):
    self.id = id
    self.name = name
    self.age = age
    self.department = department
  def show_employee(self):
    print(f"Id: {self.id}  Name: {self.name}  Age: {self.age}  Department: {self.department}")

class EmployeeManager:
  def __init__(self):
    self.all_employees = []
    self.emp_id = 1
  def add_employee(self, name, age, department):
    id = self.emp_id
    self.all_employees.append(Employee(id, name, age, department))
    self.emp_id += 1
  def show_all_employees(self):
    employee:Employee
    for employee in self.all_employees:
       employee.show_employee()
#call
emp = EmployeeManager()
emp.add_employee("Yoga", 23, "IT")
emp.add_employee("Naveen", 24, "CA")
emp.show_all_employees()