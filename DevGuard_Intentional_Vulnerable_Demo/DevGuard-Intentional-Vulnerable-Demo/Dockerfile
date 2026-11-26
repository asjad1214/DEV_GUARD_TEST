
FROM python:3.12-slim

WORKDIR /app

# Create a dedicated non-root account.
RUN useradd --create-home --uid 10001 appuser \
    && chown appuser:appuser /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=appuser:appuser app.py .

EXPOSE 5000

# Intentionally no HEALTHCHECK: retain the lower-severity demo issue.

USER appuser

CMD ["python", "app.py"]
