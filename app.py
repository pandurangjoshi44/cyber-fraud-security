from flask import Flask, render_template, request
import logging
import re


app = Flask(__name__)


logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


fraud_keywords = [
    
    "bank", "account", "blocked", "suspended", "deactivated", "verify",
    "kyc", "update", "reactivate", "login", "security", "breach",

    
    "won", "win", "lottery", "prize", "reward", "bonus", "cash",
    "refund", "credited", "debit", "payment", "transaction",

    "pan", "aadhaar", "income tax", "gst", "irctc",

   
    "amazon", "flipkart", "meesho", "paytm", "phonepe", "google pay",
    "upi", "netbanking",

    "urgent", "immediately", "within", "today", "now", "limited",
    "click", "link", "tap", "confirm", "submit",

    "otp", "code", "pin", "password",

 
    "legal", "court", "arrest", "fine", "blocked",

    
    "investment", "bitcoin", "crypto", "job offer", "work from home"
]


@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    color = ""

    if request.method == "POST":
        try:
            message = request.form.get("message", "").lower()

            if not message.strip():
                result = "⚠ Please enter a message"
                color = "orange"
            else:
                score = 0

              
                for word in fraud_keywords:
                    if word in message:
                        score += 1

                
                if re.search(r"http[s]?://|www\.", message):
                    score += 4

          
                if re.search(r"\b\d{4,6}\b", message):
                    score += 3

                
                if any(x in message for x in ["urgent", "immediately", "within", "today", "now", "24 hours"]):
                    score += 2

                
                if score >= 7:
                    result = "🚨 FRAUD ALERT! This message is dangerous."
                    color = "red"
                elif score >= 4:
                    result = "⚠ SUSPICIOUS MESSAGE. High risk."
                    color = "orange"
                else:
                    result = "✅ Message looks safe."
                    color = "green"

                app.logger.info(f"Message score: {score}")

        except Exception as e:
            app.logger.error("Processing error", exc_info=True)
            result = "❌ Internal server error"
            color = "red"

    return render_template("index.html", result=result, color=color)


if __name__ == "__main__":
    app.logger.info("Cyber Fraud Security System Started")
    app.run(debug=True)
