import logging
import sys
from logging.handlers import RotatingFileHandler

def setup_logging(log_level=logging.INFO, max_bytes=10*1024*1024, backup_count=3):
    """
    Konfiguriert das Logging für den Container.
    
    Args:
        log_level: Das Log-Level (default: INFO)
        max_bytes: Maximale Größe einer Log-Datei in Bytes (default: 10MB)
        backup_count: Anzahl der Backup-Dateien (default: 3)
    
    Returns:
        Logger-Instanz
    """
    # Root Logger holen
    logger = logging.getLogger()
    logger.setLevel(log_level)
    
    # Alle existierenden Handler entfernen
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
    
    # Format definieren
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Console Handler für STDOUT (für Portainer sichtbar)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # Optional: Rotating File Handler als Backup
    # Dies ist optional, falls du trotzdem eine lokale Datei haben möchtest
    try:
        file_handler = RotatingFileHandler(
            'logfile.log',
            maxBytes=max_bytes,
            backupCount=backup_count
        )
        file_handler.setLevel(log_level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except Exception as e:
        logger.warning(f"Konnte File Handler nicht erstellen: {e}")
    
    return logger