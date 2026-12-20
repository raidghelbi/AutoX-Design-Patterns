"""
AutoX - Runnable Design Patterns Demonstration
Requires: Python 3.8+
Run: python3 autox_design_patterns_demo.py

This is a small, standalone demonstration inspired by AutoX.
It does NOT require the incomplete Django project archive.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


# ============================================================
# 1) CREATIONAL: FACTORY METHOD
# AutoX-inspired use case: creating different vehicle objects.
# ============================================================

@dataclass
class Vehicle:
    brand: str
    model: str
    fuel_type: str

    def describe(self):
        return f"{self.brand} {self.model} ({self.fuel_type})"


class VehicleFactory(ABC):
    """Creator: declares the factory method."""

    @abstractmethod
    def create_vehicle(self, brand: str, model: str) -> Vehicle:
        pass

    def register_vehicle(self, brand: str, model: str):
        """A business operation that uses the factory method."""
        vehicle = self.create_vehicle(brand, model)
        print(f"Vehicle created successfully: {vehicle.describe()}")
        return vehicle


class PetrolVehicleFactory(VehicleFactory):
    def create_vehicle(self, brand: str, model: str) -> Vehicle:
        return Vehicle(brand, model, "PETROL")


class ElectricVehicleFactory(VehicleFactory):
    def create_vehicle(self, brand: str, model: str) -> Vehicle:
        return Vehicle(brand, model, "ELECTRIC")


def demo_factory_method():
    print("\n=== CREATIONAL PATTERN: FACTORY METHOD ===")
    print("The client chooses a factory; the factory creates the vehicle.")
    petrol_factory = PetrolVehicleFactory()
    electric_factory = ElectricVehicleFactory()

    petrol_factory.register_vehicle("Toyota", "Corolla")
    electric_factory.register_vehicle("Tesla", "Model 3")


# ============================================================
# 2) STRUCTURAL: FACADE
# AutoX-inspired use case: checking showroom membership/role.
# ============================================================

@dataclass
class Membership:
    user: str
    showroom: str
    role: str
    active: bool = True


class MembershipRepository:
    """Subsystem component: retrieves membership data."""

    def __init__(self):
        self.memberships = [
            Membership("Ali", "AutoX Setif", "OWNER", True),
            Membership("Sara", "AutoX Setif", "EMPLOYEE", True),
            Membership("Omar", "AutoX Setif", "MANAGER", False),
        ]

    def find_membership(self, user: str, showroom: str):
        for membership in self.memberships:
            if membership.user == user and membership.showroom == showroom:
                return membership
        return None


class RoleChecker:
    """Subsystem component: applies role rules."""

    def can_manage_inventory(self, membership: Membership) -> bool:
        return membership.role in ("OWNER", "MANAGER")


class ShowroomAccessFacade:
    """
    Facade: provides one simple interface over membership lookup
    and role checking.
    """

    def __init__(self):
        self.repository = MembershipRepository()
        self.role_checker = RoleChecker()

    def can_manage_inventory(self, user: str, showroom: str) -> bool:
        membership = self.repository.find_membership(user, showroom)

        if membership is None:
            print("Access denied: no membership found.")
            return False

        if not membership.active:
            print("Access denied: membership is inactive.")
            return False

        allowed = self.role_checker.can_manage_inventory(membership)
        if allowed:
            print(f"Access granted: {user} can manage inventory.")
        else:
            print(f"Access denied: {user} does not have a management role.")
        return allowed


def demo_facade():
    print("\n=== STRUCTURAL PATTERN: FACADE ===")
    print("The client calls one simple method; the Facade coordinates subsystems.")
    access = ShowroomAccessFacade()

    access.can_manage_inventory("Ali", "AutoX Setif")
    access.can_manage_inventory("Sara", "AutoX Setif")
    access.can_manage_inventory("Omar", "AutoX Setif")
    access.can_manage_inventory("Mina", "AutoX Setif")


# ============================================================
# 3) BEHAVIORAL: STRATEGY
# AutoX-inspired use case: different permissions for showroom roles.
# ============================================================

class PermissionStrategy(ABC):
    @abstractmethod
    def can_add_vehicle(self) -> bool:
        pass

    @abstractmethod
    def can_delete_vehicle(self) -> bool:
        pass


class OwnerPermissions(PermissionStrategy):
    def can_add_vehicle(self) -> bool:
        return True

    def can_delete_vehicle(self) -> bool:
        return True


class ManagerPermissions(PermissionStrategy):
    def can_add_vehicle(self) -> bool:
        return True

    def can_delete_vehicle(self) -> bool:
        return False


class EmployeePermissions(PermissionStrategy):
    def can_add_vehicle(self) -> bool:
        return False

    def can_delete_vehicle(self) -> bool:
        return False


class User:
    """Context: delegates permission decisions to a selected strategy."""

    def __init__(self, name: str, strategy: PermissionStrategy):
        self.name = name
        self.strategy = strategy

    def attempt_add_vehicle(self):
        result = self.strategy.can_add_vehicle()
        print(f"{self.name} -> Add vehicle: {'ALLOWED' if result else 'DENIED'}")

    def attempt_delete_vehicle(self):
        result = self.strategy.can_delete_vehicle()
        print(f"{self.name} -> Delete vehicle: {'ALLOWED' if result else 'DENIED'}")


def demo_strategy():
    print("\n=== BEHAVIORAL PATTERN: STRATEGY ===")
    print("The same operations use different permission strategies.")
    users = [
        User("Ali (OWNER)", OwnerPermissions()),
        User("Omar (MANAGER)", ManagerPermissions()),
        User("Sara (EMPLOYEE)", EmployeePermissions()),
    ]

    for user in users:
        user.attempt_add_vehicle()
        user.attempt_delete_vehicle()


# ============================================================
# Run all demonstrations
# ============================================================

def main():
    print("=" * 60)
    print("AutoX - DESIGN PATTERNS LIVE DEMONSTRATION")
    print("=" * 60)

    demo_factory_method()
    demo_facade()
    demo_strategy()

    print("\n" + "=" * 60)
    print("All three demonstrations finished successfully.")
    print("These are standalone educational examples inspired by AutoX,")
    print("not a claim that all three patterns existed in the original code.")
    print("=" * 60)


if __name__ == "__main__":
    main()
