# AutoX -- Design Patterns (MCLDP)

**Laboratory Work 01 -- Master 1 Software Engineering**\
**Academic Year:** 2026--2027\
**Group:** 3\
**Prepared by:** Meghriche Younes and Ghelbi Raid

------------------------------------------------------------------------

## 1. Project Overview

AutoX is a car showroom management application developed with Python,
Django, and Django REST Framework (DRF). It provides functionality for
managing showroom members, vehicles, customers, sales, leads, and car
requests.

This laboratory work demonstrates three software design patterns in the
context of AutoX:

-   **Factory Method** -- separates vehicle object creation from the
    code that uses the created objects.
-   **Facade** -- provides a simple interface for coordinating showroom
    membership and access checks.
-   **Strategy** -- encapsulates role-based permission rules in
    interchangeable strategy classes.

The pattern examples are standalone Python demonstrations inspired by
AutoX's requirements. They are educational examples and are **not
integrated into the original Django application**.

## 2. Technologies

-   Python 3.8+
-   Django
-   Django REST Framework
-   Object-Oriented Programming (OOP)
-   UML class diagrams

The three pattern demonstrations use only the Python standard library;
no third-party package installation is required to run them.

## 3. Project Structure

``` text
AutoX/
├── README.md
├── AutoX_Report_2.pdf
└── autox/
    ├── accounts/
    ├── showrooms/
    ├── vehicles/
    ├── customers/
    ├── sales/
    ├── leads/
    ├── car_requests/
    └── patterns/
        ├── 01_factory_method.py
        ├── 02_facade.py
        ├── 03_strategy.py
        └── autox_design_patterns_demo.py
```

The Django applications contain the backend modules of AutoX. The
`patterns/` directory contains the standalone implementations prepared
for this laboratory work.

## 4. Design Patterns

### 4.1 Factory Method -- Creational Pattern

**Problem addressed:** Vehicle creation can vary according to the
vehicle category. Directly creating concrete vehicle classes throughout
the application would couple client code to their implementations.

**Implementation:**

-   `Vehicle`: abstract product.
-   `PetrolVehicle` and `ElectricVehicle`: concrete products.
-   `VehicleCreator`: declares the factory method.
-   `PetrolVehicleCreator` and `ElectricVehicleCreator`: create the
    corresponding vehicle types.

**Demonstration:** The user selects a vehicle factory, then enters the
vehicle brand and model. The selected creator constructs the appropriate
vehicle.

### 4.2 Facade -- Structural Pattern

**Problem addressed:** Checking whether a showroom member can manage
inventory involves several steps, such as retrieving membership
information, checking whether the membership is active, and verifying
the member's role.

**Implementation:**

-   `MembershipRepository`: retrieves membership information.
-   `MembershipValidator`: checks membership status.
-   `RoleAuthorizer`: checks whether the role is authorized.
-   `ShowroomAccessFacade`: coordinates these components through one
    simple method.

**Demonstration:** The user enters a name and showroom. The facade
performs the checks and displays whether access is granted or denied.

### 4.3 Strategy -- Behavioral Pattern

**Problem addressed:** Different showroom roles have different
permissions. Placing all role-specific rules in one class can lead to
many conditional statements.

**Implementation:**

-   `PermissionStrategy`: common strategy interface.
-   `OwnerPermissions`: allows adding and deleting vehicles.
-   `ManagerPermissions`: allows adding vehicles but not deleting them.
-   `EmployeePermissions`: denies both operations.
-   `ShowroomUser`: context that delegates permission decisions to its
    selected strategy.

**Demonstration:** The user selects a role and tests vehicle operations.
The example also allows switching to the Manager strategy during
execution.

## 5. Requirements

-   Python 3.8 or newer.
-   A terminal or command prompt.
-   No external Python packages are required for the standalone pattern
    examples.

Check your Python installation:

``` bash
python --version
```

On some systems, use `python3` instead of `python`.

## Django Backend Source Note

This submission archive contains the AutoX Django application modules and their source files. It does not include a Django project entry point or project configuration (such as `manage.py` and a `settings.py` module). Therefore, the Django backend cannot be started from this archive alone. The three standalone design-pattern demonstrations can be run independently using the commands below.

## 6. How to Run the Demonstrations

Open a terminal and move to the `patterns` directory:

``` bash
cd autox/patterns
```

Run each pattern separately:

**Factory Method**

``` bash
python 01_factory_method.py
```

**Facade**

``` bash
python 02_facade.py
```

**Strategy**

``` bash
python 03_strategy.py
```

To run the combined demonstration of all three patterns:

``` bash
python autox_design_patterns_demo.py
```

The combined demonstration runs the Factory Method, Facade, and Strategy
examples sequentially.

## 7. Example Scenarios

The standalone examples include the following scenarios:

  -----------------------------------------------------------------------
  Pattern                             Example scenario
  ----------------------------------- -----------------------------------
  Factory Method                      Create a petrol or electric
                                      vehicle.

  Facade                              Check showroom access for an owner,
                                      employee, inactive manager, or
                                      unknown user.

  Strategy                            Compare vehicle permissions for
                                      Owner, Manager, and Employee roles.
  -----------------------------------------------------------------------

The examples use demonstration data and simplified permission rules.
They do not connect to the AutoX database or replace the authorization
rules of the Django backend.

## 8. Report

The accompanying report, `AutoX_Report_2.pdf`, presents:

-   The AutoX application and its technologies.
-   The Django MVT architecture used by the application.
-   The motivation and justification for each selected design pattern.
-   UML class diagrams.
-   Python implementations.
-   A discussion of how each pattern could potentially be integrated
    into the Django architecture.

## 9. Important Note

This laboratory work focuses on demonstrating the structure and behavior
of the three selected design patterns. The Python files in `patterns/`
are standalone educational implementations inspired by AutoX. They are
separate from the original Django application and should not be
interpreted as proof that these patterns have already been integrated
into its production code.

------------------------------------------------------------------------

**AutoX -- Design Patterns (MCLDP) -- Laboratory Work 01**
