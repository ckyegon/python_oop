#!/bin/python

# Base Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Derived Class (Inheritance from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.battery = battery

    def make_call(self, number):
        print(f"Calling {number} from {self.device_info()}...")

    def charge(self, amount):
        self.battery += amount
        print(f"{self.device_info()} charged to {self.battery}%")

# Create objects
phone1 = Smartphone("Nokia", "Lumia G20", "256GB", 50)
phone2 = Smartphone("Apple", "iPhone 14", "128GB", 39)
phone1.make_call("+254710000000")
phone2.charge(40)

print("*" * 100)
print("Activity 2")
print("*" * 100)

class Vehicle:
    def move(self):
        pass  # Generic placeholder

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()



