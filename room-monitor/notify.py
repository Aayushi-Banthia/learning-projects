import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

def send_alert(items, photo):
    try:
        sender = os.environ["SENDER_EMAIL"]
        msg = EmailMessage()
        msg["Subject"] = "Room alert: item left behind"
        msg["From"] = sender
        msg["To"] = os.environ["TEACHER_EMAIL"]
        msg.set_content(f"Detected in the empty room: {items}")
        msg.add_attachment(Path(photo).read_bytes(), maintype="image",
                           subtype="jpeg", filename=Path(photo).name)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as server:
            server.login(sender, os.environ["APP_PASSWORD"])
            server.send_message(msg)
        print("Email sent")
    except Exception as e:
        print("Email failed:", repr(e))