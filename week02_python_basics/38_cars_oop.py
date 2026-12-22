# Create a class called Car.

# Requirements:
# 1. Accept brand, color, and price.
# 2. Create a method called start_car() that prints "Car is starting!".
# 3. Create another method called display_details().
# 4. Create two car objects.

class Car():
    def __init__(self,brand,color,price):
        self.brand=brand
        self.color=color
        self.price=price
    def start_car(self):
        print("Car is starting")
    def display_details(self):
        print("Brand",self.brand)
        print("Color",self.color)
        print("Price:",self.price)

car_1=Car("BMW","Black",500000)
car_2=Car("Ford","white",30000)
car_1.start_car()
car_1.display_details()