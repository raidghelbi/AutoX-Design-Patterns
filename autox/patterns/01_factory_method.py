"""FACTORY METHOD — run: python3 01_factory_method.py"""
from abc import ABC, abstractmethod

# Product: every vehicle exposes the same operation.
class Vehicle(ABC):
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    @abstractmethod
    def describe(self):
        pass

# Concrete Products.
class PetrolVehicle(Vehicle):
    def describe(self):
        return f"{self.brand} {self.model} — PETROL"


class ElectricVehicle(Vehicle):
    def describe(self):
        return f"{self.brand} {self.model} — ELECTRIC"

# Creator: declares the factory method, but does not choose the product.
class VehicleCreator(ABC):
    @abstractmethod
    def create_vehicle(self, brand, model):
        pass

    # This business operation calls the factory method.
    def register_vehicle(self, brand, model):
        vehicle = self.create_vehicle(brand, model)
        print("Created:", vehicle.describe())
        return vehicle

# Concrete Creators decide which concrete product to instantiate.
class PetrolVehicleCreator(VehicleCreator):
    def create_vehicle(self, brand, model):
        return PetrolVehicle(brand, model)

class ElectricVehicleCreator(VehicleCreator):
    def create_vehicle(self, brand, model):
        return ElectricVehicle(brand, model)

def main():
    print("FACTORY METHOD — vehicle creation")
    print("1) Petrol  2) Electric")
    choice = input("Choose factory: ").strip()
    brand = input("Brand: ").strip()
    model = input("Model: ").strip()
    if choice == "1":
        creator = PetrolVehicleCreator()
    elif choice == "2":
        creator = ElectricVehicleCreator()
    else:
        print("Invalid choice"); return
    # Client uses the creator; it does not instantiate a concrete vehicle.
    creator.register_vehicle(brand, model)

if __name__ == "__main__":
    main()
