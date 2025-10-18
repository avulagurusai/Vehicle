class Vehicle:
    def describe(self):
        print("This is a generic vehicle.")
 
class Car(Vehicle): # Car gets features from Vehicle
    def describe(self): # Car redefines the describe method
        print("This is a sporty car.")
 
class Motorcycle(Vehicle): # Motorcycle gets features from Vehicle
    def describe(self): # Motorcycle redefines the describe method
        print("This is a fast motorcycle.")
 
# Make objects from each class
vehicle = Vehicle()
car = Car()
motorcycle = Motorcycle()
 
# Call the describe method on different objects
vehicle.describe()
car.describe()
motorcycle.describe()
