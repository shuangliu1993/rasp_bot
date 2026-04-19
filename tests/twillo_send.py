import os

from twilio.rest import Client

target_number = os.getenv("OWNER_PHONE_NUMBER", None)
phone_number = os.getenv("TWILIO_PHONE_NUMBER", None)
account_sid = os.getenv("TWILIO_SID", None)
auth_token = os.getenv("TWILIO_SECRET", None)

client = Client(account_sid, auth_token)

message = client.messages.create(
    body="Hello from Raspberry Pi!", from_=phone_number, to=target_number
)

print(message.sid)
