"""STRATEGY — run: python3 03_strategy.py"""
from abc import ABC, abstractmethod

# Strategy interface: all permission policies offer the same operations.
class PermissionStrategy(ABC):
    @abstractmethod
    def can_add_vehicle(self): pass
    @abstractmethod
    def can_delete_vehicle(self): pass

# Concrete Strategies: each role implements its own policy.
class OwnerPermissions(PermissionStrategy):
    def can_add_vehicle(self): return True
    def can_delete_vehicle(self): return True

class ManagerPermissions(PermissionStrategy):
    def can_add_vehicle(self): return True
    def can_delete_vehicle(self): return False

class EmployeePermissions(PermissionStrategy):
    def can_add_vehicle(self): return False
    def can_delete_vehicle(self): return False

# Context: delegates decisions to the currently selected strategy.
class ShowroomUser:
    def __init__(self, name, strategy):
        self.name, self.strategy = name, strategy

    def add_vehicle(self):
        result = self.strategy.can_add_vehicle()
        print(f"{self.name}: ADD vehicle -> {'ALLOWED' if result else 'DENIED'}")

    def delete_vehicle(self):
        result = self.strategy.can_delete_vehicle()
        print(f"{self.name}: DELETE vehicle -> {'ALLOWED' if result else 'DENIED'}")

    # The strategy can be replaced while the program is running.
    def change_strategy(self, new_strategy):
        self.strategy = new_strategy

def main():
    print("STRATEGY — role-based permissions")
    print("1) OWNER  2) MANAGER  3) EMPLOYEE")
    choice = input("Choose role: ").strip()
    strategies = {"1": OwnerPermissions(), "2": ManagerPermissions(),
                  "3": EmployeePermissions()}
    if choice not in strategies:
        print("Invalid choice"); return
    name = input("User name: ").strip() or "Demo user"
    user = ShowroomUser(name, strategies[choice])
    print("\nTesting operations:")
    user.add_vehicle()
    user.delete_vehicle()
    answer = input("\nSwitch to MANAGER strategy? (y/n): ").strip().lower()
    if answer == "y":
        user.change_strategy(ManagerPermissions())
        print("After changing strategy:")
        user.add_vehicle()
        user.delete_vehicle()

if __name__ == "__main__":
    main()
