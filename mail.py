import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

def send_email(message):
    load_dotenv()

    # 1. Load credentials safely from environment variables
    email_user = os.getenv("EMAIL_USER")
    email_pass = os.getenv("EMAIL_PASS") # Use an App Password for Gmail/Outlook

    # 2. Create the email message
    msg = EmailMessage()
    msg["Subject"] = "Discount was detected!"
    msg["From"] = "PriceMon"
    msg["To"] = email_user
    msg.set_content(message)


    # 3. Connect to the SMTP server and send
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(email_user, email_pass) # type: ignore
        smtp.send_message(msg)

if __name__ == "__main__":
    exit()