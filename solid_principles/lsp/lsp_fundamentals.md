# Liskov Substitution Principle (LSP)

## Definition

> **A subclass should be usable wherever its parent class is expected without breaking the program.**

Or simply:

> **If you replace a parent object with a child object, the program should still work correctly.**

---

# What does "replace the parent with the child" mean?

Suppose we have a function that expects a `Worker`.

```python
class Worker:
    def work(self):
        print("Working")


def start_work(worker: Worker):
    worker.work()
```

This function expects a `Worker` object.

Now we pass a `Worker`.

```python
start_work(Worker())
```

Output

```
Working
```

Everything works.

---

## Replacing the parent with a child

Create a child class.

```python
class Engineer(Worker):
    def work(self):
        print("Writing code")
```

Now pass the child instead.

```python
start_work(Engineer())
```

Output

```
Writing code
```

Did we change `start_work()`?

**No.**

Did the program still work?

**Yes.**

This means `Engineer` can replace `Worker`.

LSP is satisfied.

---

# A Bad Example

Now create another child.

```python
class LazyWorker(Worker):
    def work(self):
        raise Exception("I don't work")
```

Call the same function.

```python
start_work(LazyWorker())
```

Output

```
Exception: I don't work
```

The program breaks.

Why?

Because `start_work()` expected every `Worker` to work.

But `LazyWorker` broke that expectation.

This violates LSP.

---

# Visual Explanation

```
start_work(worker: Worker)
          │
          ▼
     worker.work()
```

### Case 1

```
Worker
   │
   ▼
Working

✔ Works
```

### Case 2

```
Engineer
   │
   ▼
Writing code

✔ Works
```

### Case 3

```
LazyWorker
   │
   ▼
Exception

✘ Program breaks
```

---

# The Parent Defines a Contract

Think of a parent class as making a promise.

```python
class Worker:
    def work(self):
        ...
```

This promises:

> Every Worker can work.

Every child class must keep this promise.

Good

```
Worker
   ▲
Engineer
```

Engineer works.

Promise kept.

Bad

```
Worker
   ▲
LazyWorker
```

LazyWorker throws an exception.

Promise broken.

---

# The Famous Bird Example

Many beginners write this.

```python
class Bird:
    def fly(self):
        print("Flying")
```

This tells everyone:

> Every Bird can fly.

Create a child.

```python
class Sparrow(Bird):
    pass
```

Works perfectly.

Now create another child.

```python
class Penguin(Bird):
    def fly(self):
        raise Exception("Penguins can't fly")
```

Another programmer writes:

```python
def make_bird_fly(bird: Bird):
    bird.fly()
```

Works

```python
make_bird_fly(Sparrow())
```

Fails

```python
make_bird_fly(Penguin())
```

Why?

Because the parent promised:

```
Bird → fly()
```

But Penguin cannot fulfill that promise.

LSP is violated.

---

# Better Design

Instead of assuming every bird can fly:

```
Bird
   ▲
Penguin
```

Design it like this:

```
Bird
├── FlyingBird
└── NonFlyingBird
```

Example

```python
class Bird:
    pass


class FlyingBird(Bird):
    def fly(self):
        print("Flying")


class NonFlyingBird(Bird):
    pass


class Sparrow(FlyingBird):
    pass


class Penguin(NonFlyingBird):
    pass
```

Now the function becomes

```python
def make_bird_fly(bird: FlyingBird):
    bird.fly()
```

A Penguin cannot even be passed to this function because it is not a `FlyingBird`.

The design prevents incorrect usage.

---

# Real-Life Analogy

Imagine your phone accepts any USB-C charger.

```
Phone
   │
expects
   │
USB-C Charger
```

These all work:

```
Samsung USB-C Charger
Apple USB-C Charger
Anker USB-C Charger
```

Now imagine someone sells a "USB-C charger" that provides no power.

It fits the port but never charges the phone.

```
Phone
   │
expects charger
   │
Fake Charger
   │
No charging
```

The charger has the correct type but does not provide the expected behavior.

This is similar to an LSP violation.

---

# Key Idea

LSP is **not** about inheritance.

It is about **behavior**.

The child must behave in a way that the parent promised.

---

# LSP Checklist

Before creating a subclass, ask yourself:

- Is this really an "is-a" relationship?
- Can this child replace the parent everywhere?
- Will existing code continue to work?
- Does the child keep all promises made by the parent?

If the answer is **No**, inheritance is probably the wrong design.

---

# Cheat Sheet

| Concept | Meaning |
|----------|---------|
| LSP | A child should be replaceable wherever the parent is expected. |
| Parent | Defines a contract (expected behavior). |
| Child | Must honor the parent's contract. |
| Good | Replacing the parent with the child does not break the program. |
| Bad | The child changes expected behavior or throws unexpected exceptions. |

---

# One-Line Summary

> **If a function works with the parent class, it should also work with every subclass without any changes or unexpected failures.**