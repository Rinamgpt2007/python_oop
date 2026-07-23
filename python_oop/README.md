# Object-Oriented Programming (OOP) in Python

This project covers core Object-Oriented Programming concepts in Python using an Employee Management System example.

---

## Key OOP Concepts Implemented

1. **Class Creation & Object Instantiation**:
   - `Employee` is the parent class with properties like `name`, `employee_id`, and `base_salary`.
   - Objects are instantiated using `Employee("Rahul", "EMP101", 50000)`.

2. **Inheritance**:
   - `Developer` and `Manager` child classes inherit common attributes and behavior from the `Employee` base class using `super().__init__()`.

3. **Polymorphism**:
   - Both `Developer` and `Manager` override the `calculate_salary()` and `get_details()` methods to provide role-specific calculations and output.