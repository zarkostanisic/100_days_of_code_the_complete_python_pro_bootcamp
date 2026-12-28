import os
from twilio.rest import Client
import smtplib
from dotenv import load_dotenv

# Using a .env file to retrieve the phone numbers and tokens.
load_dotenv()

class NotificationManager:

    def __init__(self):
        self.client = Client(os.environ.get("TWILIO_SID"), os.environ.get("TWILIO_AUTH_TOKEN"))
        self.smtp_address = os.environ.get("EMAIL_PROVIDER_SMTP_ADDRESS")
        self.smtp_port = int(os.environ.get("EMAIL_PROVIDER_PORT", 587))
        self.email = os.environ.get("MY_EMAIL")
        self.email_password = os.environ.get("MY_EMAIL_PASSWORD")

    def send_sms(self, message_body):
        message = self.client.messages.create(
            from_=os.environ.get("TWILIO_VIRTUAL_NUMBER"),
            body=message_body,
            to=os.environ.get("TWILIO_VERIFIED_NUMBER")
        )
        # Prints if successfully sent.
        print(message.sid)

    # Is SMS not working for you or prefer whatsapp? Connect to the WhatsApp Sandbox!
    # https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn
    def send_whatsapp(self, message_body):
        message = self.client.messages.create(
            from_=f'whatsapp:{os.environ.get("TWILIO_WHATSAPP_NUMBER")}',
            body=message_body,
            to=f'whatsapp:{os.environ.get("TWILIO_VERIFIED_NUMBER")}'
        )
        print(message.sid)

    def send_emails(self, email_list, email_body):
        with smtplib.SMTP(self.smtp_address, port=self.smtp_port) as connection:
            connection.starttls()
            connection.login(self.email, self.email_password)
            for email in email_list:
                connection.sendmail(
                    from_addr=self.email,
                    to_addrs=email,
                    msg=f"Subject:New Low Price Flight!\n\n{email_body}".encode('utf-8')
                )
