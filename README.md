# Python OOP Assignments

This repository contains solutions for **Assignment 1 and Activity 2** for Python Object-Oriented Programming (OOP).

---

## **Assignment 1: Design Your Own Class**

**Description:**  
Create a class representing anything you like. This assignment demonstrates constructors, attributes, methods, inheritance, and polymorphism.

**Example Implemented:**  
- Base class: `Smartphone`  
- Derived class: `GamingPhone`  

**Features Implemented:**  
- Constructor to initialize attributes (`brand`, `model`, `storage`, `battery`)  
- Methods:  
  - `show_specs()` – display specifications  
  - `make_call(number)` – simulate a phone call  
  - `install_app(app_name)` – simulate installing an app  
- Inheritance: `GamingPhone` inherits from `Smartphone`  
- Polymorphism: `GamingPhone` overrides `show_specs()` method  

**Files:**  
- `assignment1_smartphone.py` – Python code for Assignment 1  

---

## **Activity 2: Polymorphism Challenge**

**Description:**  
Demonstrates polymorphism by defining a common method `move()` for different vehicle classes, but each class implements it differently.

**Example Implemented:**  
- Base class: `Vehicle`  
- Derived classes: `Car`, `Plane`, `Boat`  

**Features Implemented:**  
- Same method name (`move()`) in all subclasses  
- Each subclass implements `move()` uniquely:  
  - `Car.move()` → "Driving 🚗"  
  - `Plane.move()` → "Flying ✈️"  
  - `Boat.move()` → "Sailing ⛴️"  
- Polymorphism: all vehicles can be iterated through and `move()` is called dynamically  

**Files:**  
- `assignment2_vehicles.py` – Python code for Activity 2  

---

## **How to Run**

1. Clone the repository:  
   ```bash
   git clone https://github.com/YourUsername/python-oop-assignments.git
