FROM python:3.12.9-slim

# Keeps Python from generating .pyc files in the container
ENV PYTHONDONTWRITEBYTECODE=1
# Turns off buffering for easier container logging
ENV PYTHONUNBUFFERED=1

# Install system dependencies for FreeTDS on ARM/Raspberry Pi
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        curl \
        unixodbc \
        unixodbc-dev \
        freetds-dev \
        freetds-bin \
        tdsodbc \
        build-essential \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Configure FreeTDS ODBC for ARM architecture
RUN echo "[FreeTDS]" >> /etc/odbcinst.ini \
    && echo "Description = FreeTDS Driver" >> /etc/odbcinst.ini \
    && echo "Driver = /usr/lib/aarch64-linux-gnu/odbc/libtdsodbc.so" >> /etc/odbcinst.ini \
    && echo "Setup = /usr/lib/aarch64-linux-gnu/odbc/libtdsS.so" >> /etc/odbcinst.ini \
    && echo "FileUsage = 1" >> /etc/odbcinst.ini

# Install pip requirements
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

WORKDIR /app

# Create non-root user
RUN groupadd -r appuser && useradd -r -g appuser appuser

# Copy application files and set ownership
COPY --chown=appuser:appuser main.py .
COPY --chown=appuser:appuser SQL_Wetter_raw.py .
COPY --chown=appuser:appuser sftp_upload.py . 
COPY --chown=appuser:appuser mail.py .

# Create empty files with correct ownership
RUN touch daten.json logfile.log && chown appuser:appuser daten.json logfile.log

# Switch to non-root user
USER appuser

# Entrypoint
ENTRYPOINT ["python", "./main.py"]