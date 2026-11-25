class Employee:
  def __init__(self, name, age, department):
    self.name = name
    self.age = age
    self.department = department
  def show_employee(self):
    print(f"Name: {self.name}  Age: {self.age}  Department: {self.department}")


#Call
emp = Employee("Yoganandha", 23, "IT")
emp.show_employee()