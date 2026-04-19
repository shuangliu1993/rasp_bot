from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/sms", methods=["POST"])
def sms_reply():
    # Incoming message
    incoming_msg = request.form.get("Body")
    from_number = request.form.get("From")

    print(f"Message from {from_number}: {incoming_msg}")

    # Build reply
    resp = MessagingResponse()
    resp.message(f"You said: {incoming_msg}")

    return str(resp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
