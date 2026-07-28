# Open/Closed Principle (OCP)

## Definition

> Software should be **open for extension** but **closed for modification**.

- **Open for extension** → Add new behavior.
- **Closed for modification** → Don't change existing, working code.

---

## Goal

✅ Add new features by creating new classes.

❌ Avoid modifying existing classes.

---

## Signs of OCP Violation

- Long `if/elif/else` chains
- `match` statements for different behaviors
- One class changes whenever a new feature is added

Example:

```python
if payment == "card":
    ...
elif payment == "paypal":
    ...
elif payment == "bkash":
    ...
```

---

## OCP Solution

Use:

- Abstraction (Interface / Abstract Base Class)
- Polymorphism
- Composition

Instead of:

```python
if payment == "card":
```

Do:

```python
payment.pay()
```

---

## Structure

```
            Payment (ABC)
                  ▲
        ┌─────────┼─────────┐
        │         │         │
     Card      PayPal    Bkash
```

```
PaymentService
      │
      ▼
payment.pay()
```

---

## Steps

1. Create an interface (ABC)
2. Create concrete implementations
3. Depend on the abstraction
4. Add new classes for new features

---

## Example

```python
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
```

```python
class CardPayment(Payment):
    def pay(self):
        print("Card")
```

```python
class PaymentService:
    def process(self, payment: Payment):
        payment.pay()
```

Usage:

```python
service.process(CardPayment())
```

---

## Benefits

- Easier to extend
- Less risk of breaking existing code
- Cleaner design
- Better maintainability
- Easier testing

---

## Common Real-world Examples

- Payment methods
- Notification channels
- File exporters (PDF, CSV, Excel)
- Tax calculators
- Authentication providers
- Shipping methods

---

## OCP Checklist

- Is there an `if/elif` based on type?
- Will new requirements require editing existing code?
- Can polymorphism replace the condition?
- Can a new feature be added by creating a new class only?

If YES → Apply OCP.

---

## OCP Formula

```
New Requirement
      ↓
Create New Class
      ↓
Existing Code Unchanged
```

---

## Keywords

- Open for extension
- Closed for modification
- Interface / Abstract Base Class (ABC)
- Polymorphism
- Strategy Pattern
- Composition