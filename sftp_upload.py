import paramiko
import logging
import mail as mail
import os
from dotenv import load_dotenv

# Lade Umgebungsvariablen
load_dotenv()

# Modul-Logger
logger = logging.getLogger(__name__)

# Paramiko-Logging auf WARNING setzen (unterdrückt INFO-Meldungen)
logging.getLogger("paramiko").setLevel(logging.ERROR)

def put_json():
    # Keine eigene Logging-Konfiguration; wird in main gesetzt.
    try:
        # create ssh client 
        ssh_client = paramiko.SSHClient()

        # remote server credentials aus .env
        host = os.getenv('SFTP_HOST')
        username = os.getenv('SFTP_USERNAME')
        password = os.getenv('SFTP_PASSWORD')
        port = int(os.getenv('SFTP_PORT', 22))

        ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh_client.connect(hostname=host,port=port,username=username,password=password)

        ftp = ssh_client.open_sftp()
        #files = ftp.put("daten.json", "wp-content/uploads/wetter/daten.json")
        ftp.put("daten.json", "wp-content/uploads/wetter/daten.json")
        
        # close the connection
        ftp.close()
        ssh_client.close()
    except Exception as e:
        logger.exception("Fehler beim FTP Upload")
        mail.SendError(f"Fehler beim FTP Upload: {e}")  

if __name__ == '__main__':
    
    put_json()