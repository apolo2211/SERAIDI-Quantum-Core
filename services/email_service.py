# services/email_service.py
# -*- coding: utf-8 -*-
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

def send_email(subject, body, to_email="apolo2211@gmail.com"):
    """Envoie un email via Gmail."""
    sender_email = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASSWORD")
    
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = to_email
    message["Subject"] = subject
    
    message.attach(MIMEText(body, "plain"))
    
    try:
        server = smtplib.SMTP(os.getenv("EMAIL_HOST"), os.getenv("EMAIL_PORT"))
        server.starttls()
        server.login(sender_email, password)
        server.send_message(message)
        server.quit()
        print("✅ Email envoyé avec succès")
        return True
    except Exception as e:
        print(f"❌ Erreur email: {e}")
        return False