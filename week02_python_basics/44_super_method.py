# Create a parent class called Animal.
# - Accept name.
# - Create an eat() method.
# Create a child class called Dog.
# - Accept name and breed.
# - Use super().
# - Create a bark() method.


# Expected output:
# Tommy is eating.
# Tommy is barking.
# - eat() comes from the parent class Animal.
# - bark() belongs to the child class Dog.

class Animal():
    def __init__(self,name):
        self.name=name
    def eat(self):
        print(f"{self.name} is eating")
class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name)
        self.breed=breed
    def bark(self):
        print(f"{self.name} is barking")
dog_1=Dog("Tommy","German Shepherd")
dog_1.eat()
dog_1.bark()