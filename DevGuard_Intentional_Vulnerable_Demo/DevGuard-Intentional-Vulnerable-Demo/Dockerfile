FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 5000
# INTENTIONAL HIGH: no non-root USER instruction (Trivy DS-0002).
# INTENTIONAL LOW: no HEALTHCHECK instruction (Trivy DS-0026).
CMD ["python", "app.py"]
