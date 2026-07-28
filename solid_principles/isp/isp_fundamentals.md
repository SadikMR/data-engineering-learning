# Interface Segregation Principle (ISP)

## Definition

> **Clients should not be forced to depend on methods they do not use.**

A class should implement **only the methods it actually needs**.

---

# The Problem

Suppose we have a single interface:

```python
from abc import ABC, abstractmethod

class Worker(ABC):

    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def eat(self):
        pass

    @abstractmethod
    def sleep(self):
        pass
```

Now we create two classes.

### Human

- Work ✅
- Eat ✅
- Sleep ✅

### Robot

- Work ✅
- Eat ❌
- Sleep ❌

Because `Robot` inherits from `Worker`, it must implement every method.

```python
class Robot(Worker):

    def work(self):
        print("Working")

    def eat(self):
        raise NotImplementedError

    def sleep(self):
        raise NotImplementedError
```

This is an **ISP violation**.

---

# Why is it bad?

The interface promises that every `Worker` can:

- work
- eat
- sleep

But a robot cannot eat or sleep.

This forces developers to write:

- empty methods
- fake implementations
- `NotImplementedError`

The interface is **too large (fat interface).**

---

# Solution

Split one large interface into multiple small interfaces.

```text
Worker
```

↓

```text
Workable
Eatable
Sleepable
```

Each interface contains only one responsibility.

---

## Workable

```python
from abc import ABC, abstractmethod

class Workable(ABC):

    @abstractmethod
    def work(self):
        pass
```

---

## Eatable

```python
class Eatable(ABC):

    @abstractmethod
    def eat(self):
        pass
```

---

## Sleepable

```python
class Sleepable(ABC):

    @abstractmethod
    def sleep(self):
        pass
```

---

# Human

A human implements everything.

```python
class Human(Workable, Eatable, Sleepable):

    def work(self):
        print("Working")

    def eat(self):
        print("Eating")

    def sleep(self):
        print("Sleeping")
```

---

# Robot

A robot only works.

```python
class Robot(Workable):

    def work(self):
        print("Working")
```

No unnecessary methods.

No fake implementations.

No exceptions.

---

# Before vs After

## Before (Bad)

```text
           Worker
      ┌──────┼──────┐
      │      │      │
    work() eat() sleep()
        ▲
        │
      Robot

Robot must implement:
- eat()
- sleep()
```

---

## After (Good)

```text
          Workable
              ▲
              │
            Robot

Workable
    work()

Eatable
    eat()

Sleepable
    sleep()
```

Robot implements only what it needs.

---

# Real-world Example

Imagine a university.

Large interface:

```text
Person

study()
teach()
paySalary()
takeExam()
```

### Student

Needs:

- study()
- takeExam()

But is forced to implement:

- teach()
- paySalary()

---

### Teacher

Needs:

- teach()
- paySalary()

But is forced to implement:

- takeExam()

---

## Better Design

```text
Studier
Teacher
Employee
ExamTaker
```

Then:

```text
Student
 ├── Studier
 └── ExamTaker

Professor
 ├── Teacher
 └── Employee

Accountant
 └── Employee
```

Each class implements only the interfaces it needs.

---

# When to Apply ISP

Ask yourself:

> **Does every implementation really need every method in this interface?**

If **No**, split the interface into smaller ones.

---

# Benefits

- Smaller interfaces
- Cleaner design
- No unnecessary methods
- No fake implementations
- Easier maintenance
- Easier testing
- Better flexibility

---

# ISP Checklist

✅ One interface = one role

✅ Classes implement only required interfaces

✅ No `NotImplementedError`

✅ No empty methods

✅ No unused methods

---

# Common Mistakes

❌ One interface with many unrelated methods

```python
class Worker:
    work()
    eat()
    sleep()
```

❌ Empty implementations

```python
def eat(self):
    pass
```

❌ Raising `NotImplementedError` because the class doesn't support the operation

---

# Relation with Other SOLID Principles

| Principle | Focus |
|-----------|-------|
| SRP | One class, one responsibility |
| OCP | Open for extension, closed for modification |
| LSP | Subclasses should replace parent safely |
| **ISP** | Small, role-based interfaces |
| DIP | Depend on abstractions, not concrete classes |

---

# Cheat Sheet

## Bad

```python
class Worker:
    work()
    eat()
    sleep()
```

Robot:

```text
work() ✅
eat() ❌
sleep() ❌
```

Forced to implement unnecessary methods.

---

## Good

```python
class Workable:
    work()

class Eatable:
    eat()

class Sleepable:
    sleep()
```

Human:

```text
Workable
Eatable
Sleepable
```

Robot:

```text
Workable
```

---

# Key Takeaways

- Large interfaces create unnecessary dependencies.
- Split interfaces by responsibility or role.
- A class should implement only the behaviors it actually supports.
- If a class needs empty methods or raises `NotImplementedError`, the interface is likely too large.