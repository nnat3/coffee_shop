# Coffee Shop Domain Model

**Author:** Neathan Kungu

## Overview
A Python application modeling a Coffee Shop with three main entities: Customer, Coffee, and Order.

## Classes

### Customer
- Name validation (1-15 characters)
- Track orders and coffees
- Create new orders
- Find biggest spender on specific coffee

### Coffee  
- Name validation (3+ characters)
- Track orders and customers
- Calculate order count and average price

### Order
- Links customer and coffee with price (1.0-10.0)
- Validates all inputs
- Stores all orders in class variable

## Usage
```python
from customer import Customer
from coffee import Coffee
from order import Order

# Create instances
customer = Customer("Alice")
coffee = Coffee("Espresso")
order = Order(customer, coffee, 3.50)

# Use methods
print(customer.orders())
print(coffee.num_orders())
print(Customer.most_aficionado(coffee))
```

## Files
- `customer.py` - Customer class
- `coffee.py` - Coffee class  
- `order.py` - Order class
- `debug.py` - Test examples

**Used pytest for testing code**