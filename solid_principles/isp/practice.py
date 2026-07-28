from abc import ABC, abstractmethod


# -----------------------------
# Problem: Violates ISP
# -----------------------------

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


class Human(Worker):
    def work(self):
        print("Human is working")

    def eat(self):
        print("Human is eating")

    def sleep(self):
        print("Human is sleeping")


class Robot(Worker):
    def work(self):
        print("Robot is working")

    # Forced to implement methods it doesn't need.
    def eat(self):
        raise NotImplementedError("Robot cannot eat")

    def sleep(self):
        raise NotImplementedError("Robot cannot sleep")


print("=== Problem ===")

human = Human()
human.work()
human.eat()
human.sleep()

robot = Robot()
robot.work()

try:
    robot.eat()
except NotImplementedError as e:
    print(e)

print()


# -----------------------------
# Solution: Follows ISP
# -----------------------------

class Workable(ABC):
    @abstractmethod
    def work(self):
        pass


class Eatable(ABC):
    @abstractmethod
    def eat(self):
        pass


class Sleepable(ABC):
    @abstractmethod
    def sleep(self):
        pass


class BetterHuman(Workable, Eatable, Sleepable):
    def work(self):
        print("Human is working")

    def eat(self):
        print("Human is eating")

    def sleep(self):
        print("Human is sleeping")


class BetterRobot(Workable):
    def work(self):
        print("Robot is working")


print("=== Solution ===")

human = BetterHuman()
human.work()
human.eat()
human.sleep()

robot = BetterRobot()
robot.work()