from flask import Flask, request, render_template
from twilio.twiml.messaging_response import MessagingResponse
from fraud_detector import analyze, build_reply

app = Flask(__name__)

HELP_MSG = """🩺 *FraudSurgeon* — WhatsApp Fraud Detector

Simply *forward or paste* any suspicious message to me.

I will analyze it for:
🎰 Lottery / prize scams
💸 Fake earning schemes
🔗 Suspicious links
🪪 Data harvesting attempts
💼 Job scams
🎭 Impersonation fraud
⏰ Urgency manipulation

Just send the message. I'll do the rest.
━━━━━━━━━━━━━━━━━━━━━━
_FraudSurgeon v1.0 — Stay safe 🛡️_"""
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/webhook", methods=["POST"])
def webhook():
    incoming = request.form.get("Body", "").strip()
    resp = MessagingResponse()
    msg = resp.message()

    if not incoming:
        msg.body("Please send a message to analyze.")
        return str(resp)

    lower = incoming.lower()

    # Help / greeting
    if lower in ["hi", "hello", "help", "start", "hey", "assalam", "salam"]:
        msg.body(HELP_MSG)
        return str(resp)

    # Analyze
    result = analyze(incoming)
    reply = build_reply(result, incoming)
    msg.body(reply)

    return str(resp)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
