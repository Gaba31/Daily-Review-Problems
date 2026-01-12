from abc import ABC, abstractmethod
# Set 10 (Notification System)
# A system sends notifications through different channels.
# Scenario:
# Abstract class Notification with method send()
#
# Subclasses: EmailNotification, SMSNotification, PushNotification
#
# Requirements:
# Each channel has message length constraints
#
# Handle failures using exception handling
#
# Send notifications using runtime polymorphism

class Notification(ABC):
    def __init__(self, message):
        self.message = message

    @abstractmethod
    def send(self):
        pass
