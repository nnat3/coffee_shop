from customer import Customer
from coffee import Coffee
from order import Order

# Create customers
customer1 = Customer("Alice")
customer2 = Customer("Bob")

# Create coffees
coffee1 = Coffee("Espresso")
coffee2 = Coffee("Latte")

# Create orders
order1 = Order(customer1, coffee1, 3.50)
order2 = Order(customer1, coffee2, 4.25)
order3 = Order(customer2, coffee1, 3.50)
order4 = Order(customer2, coffee1, 3.75)

# Test customer methods
print("Customer1 orders:", len(customer1.orders()))
print("Customer1 coffees:", [coffee.name for coffee in customer1.coffees()])

# Test coffee methods
print("Coffee1 orders:", coffee1.num_orders())
print("Coffee1 average price:", coffee1.average_price())
print("Coffee1 customers:", [customer.name for customer in coffee1.customers()])

# Test create_order method
new_order = customer1.create_order(coffee2, 4.50)
print("New order created, total orders for customer1:", len(customer1.orders()))

# Test most_aficionado
most_spending = Customer.most_aficionado(coffee1)
print("Most aficionado for Espresso:", most_spending.name if most_spending else "None")

print("\nAll tests completed successfully!")