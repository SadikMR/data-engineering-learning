# Dependency Inversion Principle (DIP)

## Definition

> **High-level modules should not depend on low-level modules. Both should depend on abstractions. Abstractions should not depend on details; details should depend on abstractions.**

### Simple Definition

Depend on **abstractions (interfaces/abstract classes)** instead of **concrete implementations**.

---

# Goal

Reduce coupling between classes by making them depend on interfaces rather than specific implementations.

---

# Key Concepts

- High-level module
- Low-level module
- Abstraction (Interface / Abstract Base Class)
- Dependency
- Loose Coupling
- Dependency Injection (DI)
- Constructor Injection
- Inversion of Control (IoC)

---

# What is a Dependency?

A dependency is something a class needs to perform its job.

Example:

```python
class Car:
    def __init__(self):
        self.engine = Engine()
```

Here, `Car` depends on `Engine`.

---

# Problem (Violates DIP)

```python
class UserService:
    def __init__(self):
        self.repository = MySQLRepository()

    def register(self, user):
        self.repository.save(user)
```

### Issues

- `UserService` is tightly coupled to `MySQLRepository`.
- Switching to PostgreSQL or MongoDB requires modifying `UserService`.
- Difficult to test because it always uses a real database.

---

# Solution (Follows DIP)

Create an abstraction.

```python
class UserRepository(ABC):
    @abstractmethod
    def save(self, user):
        pass
```

Implement the abstraction.

```python
class MySQLRepository(UserRepository):
    def save(self, user):
        print("Saved to MySQL")
```

```python
class PostgreSQLRepository(UserRepository):
    def save(self, user):
        print("Saved to PostgreSQL")
```

Depend on the abstraction.

```python
class UserService:
    def __init__(self, repository):
        self.repository = repository

    def register(self, user):
        self.repository.save(user)
```

Usage:

```python
repo = MySQLRepository()
service = UserService(repo)

service.register("Alice")
```

Later:

```python
repo = PostgreSQLRepository()
service = UserService(repo)
```

`UserService` never changes.

---

# Before DIP

```
UserService
      │
      ▼
MySQLRepository
```

High-level module depends directly on the low-level module.

---

# After DIP

```
             UserRepository
                   ▲
        ┌──────────┼──────────┐
        │          │          │
MySQLRepository PostgreSQLRepository MongoRepository
                   ▲
                   │
              UserService
```

Both `UserService` and the database implementations depend on the abstraction.

---

# Why is it called "Dependency Inversion"?

Normally:

```
High-Level Module
        │
        ▼
Low-Level Module
```

After applying DIP:

```
High-Level Module
        │
        ▼
   Abstraction
        ▲
        │
Low-Level Module
```

The dependency direction is inverted. Instead of the high-level module depending on the implementation, both depend on the abstraction.

---

# Dependency Injection (DI)

Dependency Injection is a technique used to implement DIP.

Instead of creating dependencies inside a class:

```python
self.repository = MySQLRepository()
```

Inject them from outside:

```python
repo = MySQLRepository()
service = UserService(repo)
```

---

# Constructor Injection

The most common form of Dependency Injection.

```python
class UserService:
    def __init__(self, repository):
        self.repository = repository
```

The dependency is provided through the constructor.

---

# Other Types of Dependency Injection

### Constructor Injection (Recommended)

```python
service = UserService(repo)
```

### Setter Injection

```python
service.set_repository(repo)
```

### Method Injection

```python
service.register(user, repo)
```

---

# DIP vs Dependency Injection

| Dependency Inversion Principle (DIP) | Dependency Injection (DI) |
|--------------------------------------|----------------------------|
| Design principle | Technique/Pattern |
| Depends on abstractions | Supplies dependencies from outside |
| Defines what should depend on what | Defines how dependencies are provided |

---

# Benefits

- Loose coupling
- Easy to extend
- Easy to replace implementations
- Easy to unit test
- Better maintainability
- Works well with the Open/Closed Principle

---

# Real-World Example

A TV does not depend on a specific device.

It depends on the **HDMI standard**.

Any compatible device can be connected:

- PlayStation
- Xbox
- Apple TV
- Laptop

Similarly, `UserService` should depend on `UserRepository`, not on `MySQLRepository`.

---

# Cheat Sheet

## ❌ Bad

```python
class UserService:
    def __init__(self):
        self.repository = MySQLRepository()
```

Depends on a concrete implementation.

---

## ✅ Good

```python
class UserService:
    def __init__(self, repository):
        self.repository = repository
```

Depends on an abstraction.

---

## Remember

```
High-Level Module
        ↓
   Abstraction
        ↑
Low-Level Module
```

Not

```
High-Level Module
        ↓
Low-Level Module
```

---

# Interview Definition

> **The Dependency Inversion Principle (DIP) states that high-level modules should not depend on low-level modules. Both should depend on abstractions. This reduces coupling, improves flexibility, and makes the system easier to extend, maintain, and test.**