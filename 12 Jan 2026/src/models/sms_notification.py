from src.models.notification import Notification

class SMSNotification(Notification):
    MAX_LENGTH = 160

    def send(self):
        if len(self.message) > self.MAX_LENGTH:
            raise Exception("SMS message exceeds length limit")
        print(f"SMS sent: {self.message}")



