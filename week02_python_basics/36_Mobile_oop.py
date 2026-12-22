# Create a class called Mobile.

# It should have:
# - Brand
# - Model
# - Price
# Create an __init__() method to store these details.

# Create a method called display_details() to print them.

# Create two objects:
# - Mobile 1: Samsung, S25, 80000
# - Mobile 2: Apple, iPhone 17, 90000

class Mobile():

    def __init__(self,brand,model,price):
        self.brand=brand
        self.model=model
        self.price=price
    def display_details(self):
        print("Mobile Brand:",self.brand)
        print("Mobile Model:",self.model)
        print("Mobile Price:₹",self.price)
        print("---------------------------")

mobile_1=Mobile("Samsung", "S25", 80000)
mobile_2=Mobile("Apple", "iPhone17",90000)
mobile_1.display_details()
mobile_2.display_details()