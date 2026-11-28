class Employee:
  def __init__(self, name, age, salary):
    self.name = name
    self.age = age
    self.__salary = salary
  
  #get salary
  def get_salary(self):
    return self.__salary
  
  #set salary
  def set_salary(self, new_salary):
    self.__salary = new_salary
  
  def show_employee(self):
    print(f"Name: {self.name}  Age: {self.age}  Salary: {self.__salary}")
#Call
emp = Employee("Yoganandha", 23, 5000)
print(emp.get_salary())
emp.set_salary(20000)
print(emp.get_salary())

emp.show_employee()

