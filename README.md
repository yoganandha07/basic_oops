
# Python OOP Practice

## About the Project

This is my beginner-level Python Object-Oriented Programming (OOP) practice project.

The project demonstrates how to create a class, initialize objects, define attributes, and implement methods using a simple real-world example of an Employee.

## Concepts Practiced

- Classes and Objects
- `__init__()` constructor
- `self` keyword
- Instance variables
- Instance methods
- Creating and using objects

## Project Structure

```text
basic_oops/
│
├── basic_class.py
└── README.md
```

## Code Explanation

### Employee Class

The `Employee` class contains:

- `name` – Employee's name
- `age` – Employee's age
- `department` – Employee's department

The `show_employee()` method displays the employee details.

```python
class Employee:
    def __init__(self, name, age, department):
        self.name = name
        self.age = age
        self.department = department

    def show_employee(self):
        print(
            f"Name: {self.name} "
            f"Age: {self.age} "
            f"Department: {self.department}"
        )


# Create an Employee object
emp = Employee("Yoganandha", 23, "IT")

# Call the method
emp.show_employee()
```

## Requirements

- Python 3.x

No external libraries are required.

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/yoganandha07/basic_oops.git
```

2. Navigate to the project folder:

```bash
cd basic_oops
```

3. Run the Python file:

```bash
python basic_class.py
```

## Expected Output

```text
Name: Yoganandha Age: 23 Department: IT
```

## Future Improvements

I plan to extend this project by practicing:

- Creating multiple employee objects
- Adding employee ID and salary
- Updating employee details
- Adding methods to calculate salary
- Implementing inheritance
- Practicing encapsulation and polymorphism
- Connecting the application to a database

## Learning Goal

The goal of this repository is to strengthen my Python OOP fundamentals and gradually build more practical applications as part of my Data Engineering learning journey.

---

**Status:** Beginner Practice Project  
**Language:** Python  
**Topic:** Object-Oriented Programming
