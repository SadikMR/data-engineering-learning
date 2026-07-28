from abc import ABC, abstractmethod


# ----------------------------
# Problem: Violates DIP
# ----------------------------

class MySQLRepository:
    def save(self, user):
        print(f"Saved '{user}' to MySQL")


class UserService:
    def __init__(self):
        # Tight coupling to a concrete implementation
        self.repository = MySQLRepository()

    def register(self, user):
        self.repository.save(user)


print("=== Problem ===")
service = UserService()
service.register("Alice")


# ----------------------------
# Solution: Follows DIP
# ----------------------------

class UserRepository(ABC):
    @abstractmethod
    def save(self, user):
        pass


class MySQLRepositoryV2(UserRepository):
    def save(self, user):
        print(f"Saved '{user}' to MySQL")


class PostgreSQLRepository(UserRepository):
    def save(self, user):
        print(f"Saved '{user}' to PostgreSQL")


class MongoRepository(UserRepository):
    def save(self, user):
        print(f"Saved '{user}' to MongoDB")


class UserServiceV2:
    def __init__(self, repository: UserRepository):
        # Depends on an abstraction, not a concrete class
        self.repository = repository

    def register(self, user):
        self.repository.save(user)


print("\n=== Solution ===")

mysql_service = UserServiceV2(MySQLRepositoryV2())
mysql_service.register("Bob")

postgres_service = UserServiceV2(PostgreSQLRepository())
postgres_service.register("Charlie")

mongo_service = UserServiceV2(MongoRepository())
mongo_service.register("David")