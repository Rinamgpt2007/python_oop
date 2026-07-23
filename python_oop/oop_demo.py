"""
Object-Oriented Programming (OOP) Demo
Demonstrates classes, objects, inheritance, and polymorphism in Python.
"""

# Base Class (Demonstrates Class Creation and Encapsulation)
class Employee:
    def __init__(self, name, employee_id, base_salary):
        self.name = name
        self.employee_id = employee_id
        self.base_salary = base_salary

    def get_details(self):
        """Returns standard employee details."""
        return f"ID: {self.employee_id} | Name: {self.name}"

    def calculate_salary(self):
        """Polymorphic method to be overridden by child classes."""
        return self.base_salary


# Derived Class 1 (Inheritance & Polymorphism)
class Developer(Employee):
    def __init__(self, name, employee_id, base_salary, programming_language):
        # Call parent class constructor
        super().__init__(name, employee_id, base_salary)
        self.programming_language = programming_language

    # Overriding method (Polymorphism)
    def calculate_salary(self):
        # Developers get a 10% bonus
        return self.base_salary * 1.10

    def get_details(self):
        return f"{super().get_details()} | Role: Developer | Language: {self.programming_language}"


# Derived Class 2 (Inheritance & Polymorphism)
class Manager(Employee):
    def __init__(self, name, employee_id, base_salary, team_size):
        super().__init__(name, employee_id, base_salary)
        self.team_size = team_size

    # Overriding method (Polymorphism)
    def calculate_salary(self):
        # Managers get a fixed bonus per team member
        return self.base_salary + (self.team_size * 500)

    def get_details(self):
        return f"{super().get_details()} | Role: Manager | Team Size: {self.team_size}"


def main():
    print("=== Object-Oriented Programming (OOP) Demonstration ===\n")

    # Object Instantiation
    emp = Employee("Rahul Sharma", "EMP101", 50000)
    dev = Developer("Aarav Verma", "DEV102", 70000, "Python")
    mgr = Manager("Priya Patel", "MGR103", 90000, 5)

    # List of objects demonstrating Polymorphism
    employees = [emp, dev, mgr]

    print("--- 🏢 Employee Directory & Salary Breakdown ---")
    for e in employees:
        print(e.get_details())
        print(f"   Calculated Monthly Salary: ₹{e.calculate_salary():,.2f}")
        print("-" * 50)


if __name__ == "__main__":
    main()