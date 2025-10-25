FROM python:3.12.9-slim

# Keeps Python from generating .pyc files in the container
ENV PYTHONDONTWRITEBYTECODE=1
# Turns off buffering for easier container logging
ENV PYTHONUNBUFFERED=1

# Install system dependencies (FreeTDS, Build Tools und libffi-dev für cffi/paramiko)
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        curl \
        unixodbc \
        unixodbc-dev \
        freetds-dev \
        freetds-bin \
        tdsodbc \
        build-essential \
        # HIER IST DIE KORREKTUR: libffi-dev für native Python-Pakete (z.B. cffi, pynacl)
        libffi-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Konfiguration des FreeTDS ODBC für ARM Architektur
# ACHTUNG: Der Pfad /usr/lib/aarch64-linux-gnu/... funktioniert nur, wenn das Basisimage 64-Bit ist.
# Wenn das Base-Image tatsächlich python:3.12.9-slim auf ARMv7 (32-Bit) emuliert, musst du den 32-Bit Pfad verwenden.
# Da du Multi-Architektur baust, gehen wir davon aus, dass das Image 64-Bit ist, da pyodbc oft den 64-Bit Pfad braucht.
RUN echo "[FreeTDS]" >> /etc/odbcinst.ini \
    && echo "Description = FreeTDS Driver" >> /etc/odbcinst.ini \
    && echo "Driver = /usr/lib/aarch64-linux-gnu/odbc/libtdsodbc.so" >> /etc/odbcinst.ini \
    && echo "Setup = /usr/lib/aarch64-linux-gnu/odbc/libtdsS.so" >> /etc/odbcinst.ini \
    && echo "FileUsage = 1" >> /etc/odbcinst.ini

WORKDIR /app

# Installiere pip requirements aus pyproject.toml
# Dieser Schritt sollte jetzt fehlerfrei durchlaufen, da libffi-dev vorhanden ist.
COPY pyproject.toml .
RUN python -m pip install --no-cache-dir .

# Create non-root user
RUN groupadd -r appuser && useradd -r -g appuser appuser

# Copy application files and set ownership
COPY --chown=appuser:appuser main.py .
COPY --chown=appuser:appuser SQL_Wetter_raw.py .
COPY --chown=appuser:appuser sftp_upload.py . 
COPY --chown=appuser:appuser mail.py .
COPY --chown=appuser:appuser logging_config.py .
# Logs-Verzeichnis sicherstellen
RUN mkdir -p /app/logs && chown appuser:appuser /app/logs
# Create empty files with correct ownership
RUN touch daten.json logs/logfile.log && chown appuser:appuser daten.json logs/logfile.log

# Switch to non-root user
USER appuser

# Entrypoint
ENTRYPOINT ["python", "./main.py"]
