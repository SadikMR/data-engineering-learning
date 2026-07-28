"""
Liskov Substitution Principle (LSP)

A subclass should be replaceable wherever its parent is expected
without breaking the program.
"""

# ======================================================
# BAD DESIGN (LSP Violation)
# ======================================================

print("\n=== BAD DESIGN ===")


class Bird:
    def fly(self):
        print("Flying")


class Sparrow(Bird):
    pass


class Penguin(Bird):
    def fly(self):
        raise NotImplementedError("Penguins can't fly")


def make_bird_fly(bird: Bird):
    bird.fly()


print("Sparrow:")
make_bird_fly(Sparrow())

print("\nPenguin:")
try:
    make_bird_fly(Penguin())
except Exception as e:
    print(e)

# ======================================================
# GOOD DESIGN (LSP Followed)
# ======================================================

print("\n=== GOOD DESIGN ===")


class Bird:
    pass


class FlyingBird(Bird):
    def fly(self):
        print("Flying")


class NonFlyingBird(Bird):
    pass


class Sparrow(FlyingBird):
    pass


class Eagle(FlyingBird):
    pass


class Penguin(NonFlyingBird):
    pass


def make_flying_bird_fly(bird: FlyingBird):
    bird.fly()


print("Sparrow:")
make_flying_bird_fly(Sparrow())

print("\nEagle:")
make_flying_bird_fly(Eagle())

print("\nPenguin:")
print("Penguin cannot be passed because it is not a FlyingBird.")