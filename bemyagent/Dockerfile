# Build context may be the repo root or this folder — pick whichever server.py exists.
FROM python:3.12-slim AS src
COPY . /src
RUN mkdir /out && if [ -f /src/bemyagent/server.py ]; then cp /src/bemyagent/server.py /out/; else cp /src/server.py /out/; fi

FROM python:3.12-slim
WORKDIR /app
COPY --from=src /out/server.py /app/server.py
ENV PYTHONUNBUFFERED=1
EXPOSE 8000
USER nobody
CMD ["python", "/app/server.py"]
