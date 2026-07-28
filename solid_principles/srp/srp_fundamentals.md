# Single Responsibility Principle (SRP)

## Definition

> **A class should have only one reason to change.**

### Simple Definition

A class should have **only one responsibility (one job).**

If a class has multiple responsibilities, a change in one responsibility may affect the others.

---

# Goal

Keep classes focused on a single responsibility.

---

# Why?

A class should do one thing and do it well.

This makes code:

- Easier to understand
- Easier to test
- Easier to maintain
- Easier to reuse
- Less likely to break when requirements change

---

# Problem (Violates SRP)

```python
class Report:
    def generate(self):
        ...

    def save_to_file(self):
        ...

    def send_email(self):
        ...
```

Responsibilities:

- Generate report
- Save report
- Send email

These are three different jobs.

If the email logic changes, the `Report` class changes.

If the file format changes, the `Report` class changes.

If the report format changes, the `Report` class changes.

The class has multiple reasons to change.

---

# Solution (Follows SRP)

Separate responsibilities into different classes.

```python
ReportGenerator
```

Only generates reports.

```python
ReportSaver
```

Only saves reports.

```python
EmailSender
```

Only sends emails.

Each class has one responsibility.

---

# Before SRP

```
Report
 ├── Generate
 ├── Save
 └── Email
```

One class does everything.

---

# After SRP

```
ReportGenerator
       │
       ▼
Generated Report

ReportSaver

EmailSender
```

Each class has one job.

---

# Benefits

- Smaller classes
- Better readability
- Easier testing
- Easier maintenance
- Better code reuse
- Lower coupling
- Higher cohesion

---

# Real-World Example

A restaurant has different employees.

Chef
- Cooks food

Cashier
- Handles payments

Waiter
- Serves customers

Imagine the chef also handled billing and served customers.

That employee would have too many responsibilities.

Software classes should also have one responsibility.

---

# Signs SRP is Violated

- Class is very large.
- Class has unrelated methods.
- Multiple teams modify the same class.
- A class changes for different reasons.
- Difficult to test.

---

# Cheat Sheet

## ❌ Bad

```
Report
 ├── Generate
 ├── Save
 └── Email
```

One class, multiple responsibilities.

---

## ✅ Good

```
ReportGenerator

ReportSaver

EmailSender
```

Each class has one responsibility.

---

# Interview Definition

> **The Single Responsibility Principle (SRP) states that a class should have only one responsibility, meaning it should have only one reason to change.**