# Final Principles of Programming Application

## Project Overview

The Online Shopping Cart application is the final portfolio project for CSC500 – Principles of Programming. This project consolidates and refines previous programming milestones into a fully functional, interactive, object-oriented Python application.

The application allows users to create and manage a shopping cart, add and remove products, modify item quantities, view product descriptions, and calculate individual and combined purchase totals.

## Features

- Customer name and date initialization.
- Adding and removing items from the shopping cart.
- Modifying item quantities using temporary objects.
- Displaying item descriptions and purchase totals.
- Case-insensitive item searches.
- Duplicate item prevention.
- Input validation and error handling.
- Successful operation confirmation messages.
- Automatic item removal when quantity is changed to zero.
- Continuous interactive menu until the user chooses to quit.

## Application Architecture

The application implements two core classes, supported by reusable input validation and user interaction functions.

### ItemToPurchase

Represents an individual product within the shopping cart.

**Attributes:**
- `name`
- `price`
- `quantity`
- `description`

**Methods:**
- `__init__()`
- `print_item_cost()`
- `print_item_description()`

### ShoppingCart

Manages customer information, product objects, and shopping cart operations.

**Attributes:**
- `customer_name`
- `current_date`
- `cart_items`

**Methods:**
- `__init__()`
- `find_item()`
- `add_item()`
- `remove_item()`
- `modify_item()`
- `get_num_items()`
- `get_cost_of_cart()`
- `print_total()`
- `print_descriptions()`

### Supporting Functions

| Function | Purpose |
|---|---|
| `read_required_text()` | Validates required textual input. |
| `read_number()` | Validates numerical input and acceptable minimum values. |
| `print_menu()` | Displays the interactive menu and processes user commands. |
| `main()` | Initializes and launches the application. |

## Interactive Menu

| Command | Action |
|:---:|---|
| `a` | Add item to cart |
| `r` | Remove item from cart |
| `c` | Change item quantity |
| `i` | Output items' descriptions |
| `o` | Output shopping cart (totals) |
| `q` | Quit |

## Requirements

- Python 3
- A terminal or Python-compatible development environment, such as Visual Studio Code.

The application uses Python's standard library and requires no external dependencies.

## Running the Application

1. Download or clone the repository.
2. Open the project directory in a terminal.
3. Execute the Python source file:

```bash
python "Module 8 Source Code.py"
```

4. Enter the customer's name and current date.
5. Select a command from the interactive menu.

## Programming Principles Demonstrated

- Object-oriented programming
- Classes, instances, and constructors
- Object composition
- Attributes and methods
- Separation of concerns
- Lists and data management
- Conditional logic and iteration
- Reusable functions
- Input validation
- Exception handling
- Formatted output
- PEP 8 coding conventions
- Software testing and validation

## Design Decisions

The application prioritizes reliability, readability, maintainability, and appropriate separation of responsibilities.

Case-insensitive searching and duplicate prevention ensure that items can be reliably identified by name. Reusable validation functions prevent common input errors while reducing redundant code.

Quantity modifications use a temporary `ItemToPurchase` object to communicate the requested change without overwriting the original product's price or description. Confirmation messages provide immediate feedback following successful cart operations.

The application uses floating-point values for prices, formatted to two decimal places. Although decimal arithmetic would be preferable for production financial applications, floating-point arithmetic remains appropriate for the scope of this introductory programming project.

## Testing and Validation

The application was tested against normal operating conditions and foreseeable input errors, including:

- Shopping cart initialization.
- Adding multiple products.
- Removing existing and nonexistent products.
- Modifying item quantities.
- Preserving original prices and descriptions during quantity changes.
- Preventing duplicate items.
- Handling invalid numerical inputs and menu commands.
- Displaying accurate item quantities and purchase totals.
- Handling empty shopping carts.
- Successfully terminating the application.

## Academic Context

**Course:** CSC500 – Principles of Programming  
**Module:** 8  
**Assignment:** Final Principles of Programming Application  
**Project:** Online Shopping Cart  
**Language:** Python

This project demonstrates the practical integration of fundamental programming principles into a cohesive, functional application, emphasizing technical correctness, defensive programming, disciplined design, and maintainable source code.
