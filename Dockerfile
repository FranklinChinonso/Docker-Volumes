# Use a lightweight Python base image
FROM python:3.11-slim


WORKDIR /app


COPY app.py .


RUN mkdir -p /data


CMD ["python", "app.py"]
