import smtplib
import os
from email.mime.text import MIMEText
import streamlit as st

def send_email(subject, body, recipients):
    """
    Sends an email using the Gmail SMTP server.

    Args:
        subject (str): The subject of the email.
        body (str): The body of the email.
        recipients (str): A comma-separated string of recipient email addresses.
    """
    # The sender's email address is hardcoded, but could also be a secret.
    sender = "testronith@gmail.com"

    # Access the password securely from Streamlit's secrets manager
    password = st.secrets["GMAIL_PASSWORD"]

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = recipients

    try:
        # Connect to the Gmail SMTP server and send the email
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smpt_server:
            smpt_server.login(sender, password)
            smpt_server.sendmail(sender, recipients, msg.as_string())
        
        st.success("Message sent successfully!")
        return True
    except Exception as e:
        st.error(f"Failed to send email: {e}")
        return False

# You can keep the commented-out code for local testing if you prefer,
# but it's not needed for the Streamlit app itself.
# subject = "Email Subject"
# body = "HELLO YALLL IF YALL ARE GETTING THIS, ITS AN AUTOMATED MSG FROM RONITH"
# sender = "testronith@gmail.com"
# recipients = [sender, "ronithdhanesh@gmail.com"]
# send_email(subject, body, recipients)
