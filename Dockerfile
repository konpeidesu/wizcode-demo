# Insecure/demo Dockerfile - intentionally simplified and unsafe for production
FROM python:3.8-slim


# Do NOT run as root in production — this Dockerfile keeps root for demo purposes
WORKDIR /app


COPY requirements.txt ./
# Installing packages without specifying hashes or pinning
RUN pip install --no-cache-dir -r requirements.txt


COPY . /app


# Expose port and run as root; also include a writable uploads directory
RUN mkdir -p /app/uploads && chmod 777 /app/uploads
EXPOSE 5000


CMD ["python", "app.py"]