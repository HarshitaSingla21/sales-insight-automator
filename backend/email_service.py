import smtplib
from email.mime.text import MIMEText
import os

def send_email(to_email, summary):

    sender = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASS")

    msg = MIMEText(summary)

    msg["Subject"] = "Sales Insight Report"
    msg["From"] = sender
    msg["To"] = to_email

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    server.login(sender, password)

    server.sendmail(sender, to_email, msg.as_string())

    server.quit()
