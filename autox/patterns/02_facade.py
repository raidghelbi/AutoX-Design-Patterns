"""FACADE — run: python3 02_facade.py"""

# Subsystem 1: find the user's membership.
class MembershipRepository:
    def __init__(self):
        self.data = [
            {"user":"Ali","showroom":"AutoX Setif","role":"OWNER","active":True},
            {"user":"Sara","showroom":"AutoX Setif","role":"EMPLOYEE","active":True},
            {"user":"Omar","showroom":"AutoX Setif","role":"MANAGER","active":False},
        ]
    def find(self, user, showroom):
        print("[Repository] Looking up membership")
        for item in self.data:
            if item["user"].lower() == user.lower() and item["showroom"].lower() == showroom.lower():
                return item
        return None

# Subsystem 2: check membership status.
class MembershipValidator:
    def is_active(self, membership):
        print("[Validator] Checking active status")
        return membership["active"]

# Subsystem 3: check the role's authority.
class RoleAuthorizer:
    def can_manage_inventory(self, membership):
        print("[Authorizer] Checking role")
        return membership["role"] in ("OWNER", "MANAGER")

# Facade: exposes one simple operation and coordinates the subsystems.
class ShowroomAccessFacade:
    def __init__(self):
        self.repository = MembershipRepository()
        self.validator = MembershipValidator()
        self.authorizer = RoleAuthorizer()

    def can_manage_inventory(self, user, showroom):
        print("[Facade] Starting access check")
        membership = self.repository.find(user, showroom)
        if membership is None:
            print("DENIED: membership not found"); return False
        if not self.validator.is_active(membership):
            print("DENIED: membership inactive"); return False
        if not self.authorizer.can_manage_inventory(membership):
            print("DENIED: role is not allowed"); return False
        print("GRANTED: user can manage inventory")
        return True

def main():
    print("FACADE — showroom access")
    print("Try Ali (owner), Sara (employee), Omar (inactive manager), or Mina (unknown)")
    user = input("Username: ").strip()
    showroom = input("Showroom [AutoX Setif]: ").strip() or "AutoX Setif"
    # Client calls only the Facade, not each subsystem separately.
    ShowroomAccessFacade().can_manage_inventory(user, showroom)

if __name__ == "__main__":
    main()
