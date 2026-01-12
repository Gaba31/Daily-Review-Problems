from src.models.notification import Notification

class PushNotification(Notification):
    MAX_LENGTH = 256

    def send(self):
        if len(self.message) > self.MAX_LENGTH:
            raise Exception("Push notification exceeds length limit")
        print(f"Push notification sent: {self.message}")


push_noti = PushNotification("This is my push notification message")
