import random
import datetime
import threading

from billing_utils import calculate_tax


# Q1: Create Product class
class Product:

    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price

    # Display product details
    def display(self):
        print(self.pid, self.name, self.price)


# Q2: Create ShoppingCart class
class ShoppingCart:

    def __init__(self):
        self.products = []

    # Q3: Add product to cart
    def add_product(self, product, quantity):

        if quantity <= 0:
            raise ValueError("Invalid product quantity")

        self.products.append((product, quantity))
        print("Product added successfully")

    # Remove product from cart
    def remove_product(self, pid):

        for item in self.products:
            if item[0].pid == pid:
                self.products.remove(item)
                print("Product removed successfully")
                return

        print("Product not found")

    # Q4: Calculate total bill
    def total_bill(self):

        total = 0

        for product, quantity in self.products:
            total += product.price * quantity

        return total

    # Q5: Exception handling
    def safe_add(self, product, quantity):

        try:
            self.add_product(product, quantity)

        except ValueError as e:
            print("Error:", e)

    # Q9: Static method for discount
    @staticmethod
    def discount(amount):

        return amount * 0.10


# Q6: Generate random Order ID
order_id = random.randint(1000, 9999)
print("Order ID:", order_id)


# Q7: Display order date
order_date = datetime.datetime.now()
print("Order Date:", order_date)


# Create products
p1 = Product(101, "Laptop", 50000)
p2 = Product(102, "Mouse", 500)

# Display products
p1.display()
p2.display()


# Create shopping cart
cart = ShoppingCart()

# Add products
cart.safe_add(p1, 1)
cart.safe_add(p2, 2)

# Try invalid quantity
cart.safe_add(p1, -1)

# Display total bill
total = cart.total_bill()
print("Total Bill:", total)


# Q8: Use billing utility module
tax = calculate_tax(total)
print("Tax:", tax)


# Q9: Calculate discount
discount = ShoppingCart.discount(total)
print("Discount:", discount)

final_amount = total + tax - discount
print("Final Amount:", final_amount)


# Q10: Multithreading to process multiple bills
def process_bill(bill_no, amount):

    print("Processing Bill:", bill_no)
    print("Bill Amount:", amount)


# Create threads
t1 = threading.Thread(target=process_bill, args=(1, 5000))
t2 = threading.Thread(target=process_bill, args=(2, 7000))

# Start threads
t1.start()
t2.start()

# Wait for threads to complete
t1.join()
t2.join()

print("All bills processed successfully")