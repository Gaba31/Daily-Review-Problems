from src.models.email_notification import EmailNotification
from src.models.sms_notification import SMSNotification
from src.models.push_notification import PushNotification

class Main:
    @staticmethod
    def main():
        print("Program is started")




if __name__ == "__main__":
    Main.main()
    sms = SMSNotification("This is my sms message")
    sms.send()
    email = EmailNotification("THis is my email message")
    email.send()
    push_msg = PushNotification("Hello this is my push notification message")
    push_msg.send()



