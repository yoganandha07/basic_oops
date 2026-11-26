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


#Multiple Objects
emp1 = Employee("Yoganandha", 23, "IT")
emp2 = Employee("Nithin", 24, "IT")
emp3 = Employee("Ramu", 22, "CA")
emp4 = Employee("Raju", 23, "MA")
emp5 = Employee("Naveen", 26, "CA")

all_emps = [emp1, emp2, emp3, emp4, emp5]

#show all employees
for employee in all_emps:
  employee.show_employee()

