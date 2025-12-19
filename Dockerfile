# --------- BUILD STAGE ---------
FROM python:3.11-slim AS builder

WORKDIR /app

# Install dependencies
COPY app/requirements.txt .
RUN pip install --upgrade pip && pip install --user -r requirements.txt

# Copy source code
COPY app/ ./
COPY keys/ /app/keys/



# --------- RUNTIME STAGE ---------
FROM python:3.11-slim

WORKDIR /app

# Copy installed dependencies from builder
COPY --from=builder /root/.local /root/.local

ENV PATH=/root/.local/bin:$PATH
ENV TZ=UTC

# Copy app code
COPY app/ ./
COPY scripts/ ./scripts/


# Create volumes for persistent storage
VOLUME ["/data", "/cron"]

# Expose API port
EXPOSE 8080

# Copy and setup cron
RUN apt-get update && apt-get install -y cron && rm -rf /var/lib/apt/lists/*

COPY cronjob /etc/cron.d/totp-cron
RUN chmod 0644 /etc/cron.d/totp-cron && crontab /etc/cron.d/totp-cron

# Start cron + API
CMD cron -f & uvicorn main:app --host 0.0.0.0 --port 8080


COPY scripts/ ./scripts/
COPY cronjob /etc/cron.d/totp-cron
RUN chmod 0644 /etc/cron.d/totp-cron && crontab /etc/cron.d/totp-cron
