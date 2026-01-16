FROM python:3.10-slim
WORKDIR /app
COPY simpleintrest.py .
CMD ["python", "simpleintrest.py"]