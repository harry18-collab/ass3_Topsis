from flask import Flask, render_template, request
import os, re
from topsis_logic import run_topsis
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

EMAIL = "harshitchugh35@gmail.com"
APP_PASSWORD = "oxhqsavthctknprv"  # Gmail app password

@app.route("/")
def home():
    return render_template("template.html")

@app.route("/submit", methods=["POST"])
def submit():
    file = request.files["file"]
    weights = request.form["weights"]
    impacts = request.form["impacts"]
    email = request.form["email"]

    # validations
    if len(weights.split(",")) != len(impacts.split(",")):
        return "Weights and impacts count must be equal"

    for i in impacts.split(","):
        if i not in ["+", "-"]:
            return "Impacts must be + or -"

    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return "Invalid email format"

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    output_file = "result.csv"
    run_topsis(filepath, weights, impacts, output_file)

    # Send mail
    msg = EmailMessage()
    msg["Subject"] = "TOPSIS Result"
    msg["From"] = EMAIL
    msg["To"] = email
    msg.set_content("Attached is your TOPSIS result file.")

    with open(output_file, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="octet-stream", filename="result.csv")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL, APP_PASSWORD)
        server.send_message(msg)

    return "Result sent to your email successfully!"

if __name__ == "__main__":
    app.run(debug=True)
