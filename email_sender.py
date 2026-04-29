import smtplib
from email.mime.text import MIMEText


EMAIL = "robertchristian128@gmail.com"
APP_PASSWORD = "ylzxgrkvflshophl"

def send_email(message):

    msg = MIMEText(message)
    msg["Subject"] = "⚠️ Low Stock Alert"
    msg["From"] = EMAIL
    msg["To"] = "x89logistics@outlook.com"

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(EMAIL, APP_PASSWORD)
            server.send_message(msg)


    except Exception as e:
        print("❌ Error sending email:", e)