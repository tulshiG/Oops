# Task 3: Vehicle Management System
# Level: Intermediate
# Concepts: Single inheritance, multiple inheritance, method overriding, super().
# Requirements
# 12. Create a Vehicle parent class with brand and model attributes.
# 13. Create Car and Bike classes that inherit from Vehicle.
# 14. Override display_details() in both child classes.
# 15. Use super() to initialize parent-class attributes.
# 16. Create Camera and MusicPlayer classes, then create a SmartPhone class that inherits from both and uses their
# methods.

class Vehicle:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand, model)
    def display_details(self):
        print(f"=========\nCAR\n============\nBrand: {self.brand}\nModel:{self.model}")
class Bike(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand, model)
    def display_details(self):
        print(f"=========\nBike\n============\nBrand: {self.brand}\nModel:{self.model}")
car=Car("TATA","s6")
bike=Bike("R15",'s10')
car.display_details()
bike.display_details()
class Camera:
    def click(self):
        print("click picture")
class Musicplayer:
    def play(self):
        print("play music")
class Smartphone(Camera,Musicplayer):
    pass
smartph=Smartphone()
smartph.click()
smartph.play()
