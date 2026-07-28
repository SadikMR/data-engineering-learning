# the given class for managing different types of notifications. It violates the Open/Closed Principle (OCP) because it requires modification whenever a new notification type is added. To adhere to OCP, we can refactor the code by creating separate classes for each notification type and using polymorphism.
class NotificationService:
    def send(self, notification_type, message):
        if notification_type == "email":
            print(f"Sending Email: {message}")

        elif notification_type == "sms":
            print(f"Sending SMS: {message}")

        elif notification_type == "push":
            print(f"Sending Push Notification: {message}")

# A new requirement arrives:

# The system must support WhatsApp notifications, and more notification types may be added in the future.

from abc import ABC, abstractmethod


class Notification(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        pass


class EmailNotification(Notification):
    def send(self, message: str) -> None:
        print(f"Sending Email: {message}")


class SMSNotification(Notification):
    def send(self, message: str) -> None:
        print(f"Sending SMS: {message}")


class PushNotification(Notification):
    def send(self, message: str) -> None:
        print(f"Sending Push Notification: {message}")

# Extending the system to support WhatsApp notifications without modifying existing code, adhering to the Open/Closed Principle (OCP).
class WhatsAppNotification(Notification):
    def send(self, message: str) -> None:
        print(f"Sending WhatsApp: {message}")


class NotificationService:
    def send(self, notification: Notification, message: str) -> None:
        notification.send(message)


notification_service = NotificationService()

notification_service.send(EmailNotification(), "Hello from Email")
notification_service.send(SMSNotification(), "Hello from SMS")
notification_service.send(PushNotification(), "Hello from Push")
notification_service.send(WhatsAppNotification(), "Hello from WhatsApp")