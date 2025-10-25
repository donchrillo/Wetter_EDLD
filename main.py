import SQL_Wetter_raw as wetter
import time
import json
import logging
import sftp_upload as ftp
import mail as mail

from logging_config import setup_logging

# Logging konfigurieren (am Anfang der Datei, vor anderen Importen die logging nutzen)
logger = setup_logging(log_level=logging.INFO, max_bytes=10*1024*1024, backup_count=3)


def make_json():
    
    logger.info("Programm ordentlich gestartet!")

    while True:
        try:
            data = wetter.getWetter()
        
            with open("daten.json", "w") as outfile:
                json.dump(data, outfile, indent=2)

            # FTP-Upload
            ftp.put_json()
            #Pause von 2 minuten
            time.sleep(120)
            #no return | Just safe the file for FTP Upload
        except Exception as e:
            logger.exception("Fehler beim Ausführen von Main")
            mail.SendError(f"Fehler beim Ausführen von Main: {e}")              
            #Pause von 10min
            time.sleep(600)


if __name__ == "__main__":
    make_json()
