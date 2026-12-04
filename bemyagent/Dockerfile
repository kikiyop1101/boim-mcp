FROM python:3.12-slim
WORKDIR /app
COPY bemyagent/server.py /app/server.py
ENV PORT=8000 PYTHONUNBUFFERED=1
EXPOSE 8000
USER nobody
CMD ["python", "/app/server.py"]
