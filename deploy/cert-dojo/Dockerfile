FROM python:3.12-slim
WORKDIR /opt/dojo
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends tzdata \
    && rm -rf /var/lib/apt/lists/* \
    && groupadd --gid 10001 dojo && useradd --uid 10001 --gid 10001 --no-create-home dojo \
    && install -d -o 10001 -g 10001 -m 0700 /data
COPY simulator/ simulator/
COPY tracks/ocp-java25/ tracks/ocp-java25/
COPY tracks/spring-professional/ tracks/spring-professional/
USER 10001:10001
CMD ["python","simulator/app.py","--private-proxy-network","--private-proxy-spring","--db","/data/live/attempts.sqlite3"]
