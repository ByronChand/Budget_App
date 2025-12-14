# Budget App

A simple Python application to help you manage your finances by tracking deposits, withdrawals, and transfers across different categories, as well as visualizing spending with a percentage chart.

This project fulfills the requirements for a lab that builds a `Category` class with a ledger and a spending chart.

---

## Table of Contents

* [Features](#features)
* [Installation](#installation)
* [Usage](#usage)
* [API](#api)

  * [Category Class](#category-class)
  * [create_spend_chart Function](#create_spend_chart-function)
* [Examples](#examples)
* [License](#license)

---

## Features

* Create budget categories (e.g., Food, Clothing, Entertainment).
* Deposit money into a category with an optional description.
* Withdraw money with automatic balance checking.
* Transfer money between categories.
* Display category ledger in a neatly formatted string.
* Generate a vertical bar chart showing the percentage of spending per category.

---

## Installation

No external libraries are required. Simply clone the repository or copy the code into your Python environment:

```bash
git clone <repository_url>
```

---

## Usage

1. Import the `Category` class and `create_spend_chart` function into your Python script.
2. Create instances of the `Category` class for each spending category.
3. Use the methods to deposit, withdraw, and transfer money.
4. Print the category to see a formatted ledger.
5. Use `create_spend_chart` to visualize spending percentages.

---

## API

### Category Class

The main class for managing a budget category.

#### Initialization

```python
category = Category(name)
```

* `name` (str): The name of the budget category.
* Creates an empty ledger to store transactions.

#### Methods

* **deposit(amount, description='')**
  Adds funds to the category.

  * `amount` (float): Amount to deposit.
  * `description` (str, optional): Transaction description. Default is an empty string.

* **withdraw(amount, description='')**
  Withdraws funds if enough balance exists.
  Returns `True` if successful, `False` otherwise.

  * `amount` (float): Amount to withdraw.
  * `description` (str, optional): Transaction description.

* **get_balance()**
  Returns the current balance of the category.

* **transfer(amount, category)**
  Transfers funds to another category if sufficient balance exists.
  Returns `True` if successful, `False` otherwise.

  * `amount` (float): Amount to transfer.
  * `category` (Category): Destination category object.

* **check_funds(amount)**
  Checks if the requested amount is available.
  Returns `True` if sufficient funds exist, `False` otherwise.

#### Printing a Category

Using `print(category)` displays:

* Category name centered within `*` symbols (30 characters total).
* Ledger entries with description left-aligned (23 characters max) and amounts right-aligned (2 decimal places, max 7 characters).
* Total balance at the bottom.

Example:

```
*************Food*************
deposit                1000.00
groceries               -10.15
restaurant and more fo  -15.89
Transfer to Clothing    -50.00
Total: 923.96
```

---

### create_spend_chart Function

Generates a bar chart showing the percentage of spending for each category.

#### Usage

```python
chart = create_spend_chart([food, clothing, entertainment])
print(chart)
```

* Accepts a list of `Category` instances.
* Calculates spending percentages from withdrawals only.
* Rounds percentages to the nearest 10.
* Displays a vertical bar chart with `o` representing spending.
* Category names are displayed vertically under the chart.

Example output:

```
Percentage spent by category
100|          
 90|          
 80|          
 70|          
 60| o        
 50| o        
 40| o        
 30| o        
 20| o  o     
 10| o  o  o  
  0| o  o  o  
    ----------
     F  C  E  
     o  l  n  
     o  o  t  
     d  t  e  
        h  r  
        i  t  
        n  a  
        g  i  
           n  
           m  
           e  
           n  
           t  
```

---

## Examples

```python
# Create categories
food = Category('Food')
clothing = Category('Clothing')
entertainment = Category('Entertainment')

# Add transactions
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing.deposit(500, 'initial deposit')
food.transfer(50, clothing)

# Print ledger
print(food)
print(clothing)

# Generate and print spending chart
print(create_spend_chart([food, clothing, entertainment]))
```
