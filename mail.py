import smtplib, ssl
from email.message import EmailMessage
import logging
import os
from dotenv import load_dotenv

# Lade Umgebungsvariablen
load_dotenv()


def SendError(message):
    port = int(os.getenv('SMTP_PORT', 465))
    smtp_server = os.getenv('SMTP_SERVER')
    sender_email = os.getenv('SENDER_EMAIL')
    receiver_email = os.getenv('RECEIVER_EMAIL')
    password = os.getenv('EMAIL_PASSWORD')

    msg = EmailMessage()
    msg.set_content(message)

    msg['Subject'] = 'Fehler in EDLD Wetterdatenverarbeitung'
    msg['From'] = sender_email
    msg['To'] = receiver_email

    # Konfiguriere das Logging
    logging.basicConfig(filename='logfile.log', level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s', encoding='utf-8')
    
    try:
        # Send the message via our own SMTP server.
        server = smtplib.SMTP_SSL(smtp_server, port)
        server.login(sender_email, password)
        server.send_message(msg)
        server.quit()
        print("gesendet in Sendmail: ")
    except Exception as e:
        logging.error(f"Fehler bei Sendmail: {e}")


if __name__ == '__main__':
    SendError("Error Text")
