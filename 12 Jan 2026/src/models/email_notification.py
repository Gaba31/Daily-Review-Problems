from src.models.notification import Notification

class EmailNotification(Notification):
    MAX_LENGTH = 1000

    def send(self):
        if len(self.message) > self.MAX_LENGTH:
            raise Exception("Email message exceeds length limit")
        print(f"Email sent: {self.message}")


