FROM python:3.12-slim
WORKDIR /app
COPY barbieri_jacopo2627.py .
COPY import_data.py .
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
EXPOSE 8888
CMD ["sh","-c","python import_data.py && exec barbieri_jacopo2627.py"]
