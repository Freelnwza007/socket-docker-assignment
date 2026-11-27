FROM python:3.10-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
RUN pip install --no-cache-dir Flask
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]