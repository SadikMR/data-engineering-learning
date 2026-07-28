# SOLID Principles Foundation

Before learning the five SOLID principles, it's important to understand the concepts they are built upon. These foundational ideas explain **why SOLID exists** and how it helps create maintainable, flexible, and scalable software.

---

# 1. Why Code Becomes Difficult to Maintain

Imagine the first version of an application.

```text
OrderService
    └── create_order()
```

Simple.

As new requirements arrive:

```text
OrderService
    ├── create_order()
    └── calculate_discount()
```

A month later:

```text
OrderService
    ├── create_order()
    ├── calculate_discount()
    └── send_email()
```

Six months later:

```text
OrderService
    ├── create_order()
    ├── calculate_discount()
    ├── send_email()
    ├── save_to_database()
    ├── generate_invoice()
    ├── cancel_order()
    ├── refund_order()
    └── validate_coupon()
```

Now several problems appear:

- One class has multiple responsibilities.
- Every new feature modifies the same file.
- Testing becomes difficult.
- Bugs become more likely.
- New developers need more time to understand the class.

SOLID provides principles to prevent classes from growing into large, difficult-to-maintain "God classes."

---

# 2. Coupling

## Definition

**Coupling** measures how dependent one class is on another.

The more one class depends on another specific class, the more tightly coupled they are.

---

## Tight Coupling ❌

```python
class MySQLDatabase:
    def save(self):
        print("Saving to MySQL")


class UserService:
    def __init__(self):
        self.database = MySQLDatabase()
```

Relationship:

```text
UserService
      │
      ▼
MySQLDatabase
```

If the database changes to PostgreSQL, `UserService` must also change.

This is **tight coupling**.

---

## Loose Coupling ✅

```python
from abc import ABC, abstractmethod


class Database(ABC):
    @abstractmethod
    def save(self):
        pass


class MySQLDatabase(Database):
    def save(self):
        print("Saving to MySQL")


class UserService:
    def __init__(self, database: Database):
        self.database = database
```

Relationship:

```text
UserService
      │
      ▼
 Database
   ▲
   │
MySQL
Postgres
MongoDB
```

Now `UserService` depends on the `Database` abstraction instead of a specific implementation.

Changing the database no longer requires modifying `UserService`.

---

## Rule

High coupling leads to:

- More dependencies
- More code changes
- More bugs
- Difficult testing

Low coupling leads to:

- Easier maintenance
- Easier testing
- Easier replacement of components
- Better flexibility

---

# 3. Cohesion

## Definition

**Cohesion** measures how closely related the responsibilities inside a class are.

---

## High Cohesion ✅

```python
class EmailService:
    def send(self): ...
    def validate_email(self): ...
    def schedule_email(self): ...
```

Every method is related to email.

---

## Low Cohesion ❌

```python
class Utility:
    def send_email(self): ...
    def calculate_salary(self): ...
    def connect_database(self): ...
    def print_invoice(self): ...
```

These methods have unrelated responsibilities.

This class has low cohesion.

---

## Rule

Good software aims for:

- High Cohesion ✅
- Loose Coupling ✅

---

# 4. Composition vs Inheritance

## Inheritance ("is-a")

```text
Vehicle
     ▲
     │
    Car
```

A **Car is a Vehicle**.

Inheritance represents an **is-a** relationship.

---

## Composition ("has-a")

```text
Car
 ├── Engine
 ├── Wheel
 └── GPS
```

A **Car has an Engine**.

Composition represents a **has-a** relationship.

---

## Example

```python
class Engine:
    pass


class Car:
    def __init__(self):
        self.engine = Engine()
```

`Car` does not inherit from `Engine`.

It contains an `Engine`.

---

## Why Composition Is Often Preferred

Suppose multiple engine implementations exist.

```text
            Car
             │
        has an Engine
             │
      ┌──────┴──────┐
      │             │
 PetrolEngine   ElectricEngine
                     │
               DieselEngine
```

The `Car` class doesn't change.

Only the engine object changes.

For example:

```python
car = Car(PetrolEngine())

# Later
car = Car(ElectricEngine())
```

The car's behavior changes without modifying the `Car` class.

Composition makes code:

- More flexible
- Easier to extend
- Easier to test
- Less tightly coupled

---

# 5. Polymorphism

## Definition

**Polymorphism** allows different objects to respond to the same method call in their own way.

---

## Example

```python
class Animal:
    def speak(self):
        pass


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"
```

Using them:

```python
animals = [Dog(), Cat()]

for animal in animals:
    print(animal.speak())
```

Output:

```text
Woof
Meow
```

The loop doesn't need to know whether it's working with a `Dog` or a `Cat`.

It simply calls `speak()`.

This is polymorphism.

---

# 6. Interfaces (Abstract Base Classes in Python)

Python doesn't have interfaces like Java or C#, but it provides **Abstract Base Classes (ABCs)**.

```python
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self):
        pass
```

Every subclass must implement `pay()`.

```python
class CardPayment(Payment):
    def pay(self):
        print("Card Payment")


class PaypalPayment(Payment):
    def pay(self):
        print("PayPal Payment")
```

Now application code can work with any `Payment` implementation without caring about the concrete class.

---

# How These Concepts Connect to SOLID

| Foundation | Connection to SOLID |
|------------|---------------------|
| Difficult-to-maintain code | Explains why SOLID exists |
| Coupling | Dependency Inversion Principle (DIP) reduces coupling |
| Cohesion | Single Responsibility Principle (SRP) increases cohesion |
| Composition vs Inheritance | Open/Closed Principle (OCP) and Liskov Substitution Principle (LSP) often favor composition over unnecessary inheritance |
| Polymorphism | OCP extends behavior through polymorphism instead of modifying existing code |
| Interfaces / ABCs | Dependency Inversion Principle (DIP) and Interface Segregation Principle (ISP) rely on abstractions |

---

# Key Takeaways

Before learning the five SOLID principles, remember these goals:

- **High Cohesion:** A class should focus on one closely related responsibility.
- **Loose Coupling:** Classes should depend on each other as little as possible.
- **Composition over Inheritance:** Prefer composition unless there is a clear **is-a** relationship.
- **Polymorphism:** Write code against abstractions so different implementations can be used interchangeably.
- **Interfaces / ABCs:** Depend on contracts (abstractions), not concrete implementations.

Understanding these concepts makes the five SOLID principles much easier to learn because each principle is built upon one or more of these foundations.