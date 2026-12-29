FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt requirements.txt
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1
ENV HEXORA_LANGUAGE=id-ID

CMD ["python", "main.py"]
