# Create a class called Mobile.
# - Accept brand, model and price.
# - Create a __str__() method.
# - Return all details in one readable string.
# - Create two Mobile objects.
# - Print both objects directly.

# Expected output:
# Brand: Samsung
# Model: S25
# Price: ₹80000

# Brand: Apple
# Model: iPhone 17
# Price: ₹90000
class Mobile():
    def __init__(self,brand,model,price):
            self.brand=brand
            self.model=model
            self.price=price
    def __str__(self):
        return f"Mobile: {self.brand}\nModel:{self.model}\nPrice:₹{self.price}  \n"
mobile_1=Mobile("Samsung","s25",80000)
mobile_2=Mobile("Apple","iphone 17",90000)
print(mobile_1)
print(mobile_2)