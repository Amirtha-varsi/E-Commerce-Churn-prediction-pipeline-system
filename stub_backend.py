



"""
Real-time e-shop backend.
• Accepts real customer JSON data
• Sends it to HF predictor API
• If churn risk == 1, sends retention e-mail
"""

from flask import Flask, jsonify, request
import requests, os, smtplib
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.utils import formataddr

# ── Load ENV ───────────────────────────────────────────
load_dotenv()

EMAIL_USER  = os.getenv("EMAIL_USER")
EMAIL_PASS  = os.getenv("EMAIL_PASS")
API_URL     = os.getenv("CHURN_API")
TEST_EMAIL  = os.getenv("TEST_EMAIL", EMAIL_USER)

# ── Flask app ─────────────────────────────────────────
app = Flask(__name__)

# ───────────────────────────────────────────────────────
# REAL-TIME PREDICTION ENDPOINT
# ───────────────────────────────────────────────────────
@app.post("/predict-login")
def predict_login():
    """
    Receives real customer JSON from frontend.
    Sends to ML API.
    Returns action decision.
    """

    customer = request.json

    if not customer:
        return jsonify({"error": "No JSON payload received"}), 400

    try:
        # Call Hugging Face API
        response = requests.post(API_URL, json=customer, timeout=15)
        response.raise_for_status()

        churn_flag = response.json()["churn_prediction"]
        print(f"✅ Predictor responded: {churn_flag}")

    except Exception as exc:
        return jsonify({"error": f"API error: {exc}"}), 500

    # ── Act on result ─────────────────────────────────
    if churn_flag == 1:
        try:
            send_email(TEST_EMAIL)
            message = "High risk; Email sent"
        except Exception as exc:
            return jsonify({"error": f"Email failed: {exc}"}), 500
    else:
        message = "Low risk; No action"

    return jsonify({
        "churn_prediction": churn_flag,
        "action": message
    }), 200


# ───────────────────────────────────────────────────────
# EMAIL HELPER
# ───────────────────────────────────────────────────────
def send_email(recipient):

    msg = MIMEText(
        "Here’s 10% off your next order. Code: WELCOME10"
    )

    msg["Subject"] = "🛒 A Little Gift to Welcome You Back!"
    msg["From"]    = formataddr(("E-Shop", EMAIL_USER))
    msg["To"]      = recipient

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.sendmail(EMAIL_USER, recipient, msg.as_string())

    print(f"📧 Email sent to {recipient}")


# ───────────────────────────────────────────────────────
# HEALTH CHECK
# ───────────────────────────────────────────────────────
@app.get("/")
def home():
    return jsonify({"status": "Backend is running"}), 200


# ── Entry-point for `flask run` is still `app` ────────
