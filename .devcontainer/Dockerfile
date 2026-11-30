FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

USER root

# Se retira el repo de Yarn de la imagen base, cuya clave pública está
# caducada y hace fallar apt-get update.
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH="${JAVA_HOME}/bin:${PATH}"
ENV SPARK_CONF_DIR=/opt/spark-conf
ENV PYSPARK_PYTHON=python
ENV PYSPARK_DRIVER_PYTHON=python

RUN rm -f /etc/apt/sources.list.d/yarn.list \
    && apt-get update \
    && apt-get install -y --no-install-recommends openjdk-17-jdk-headless ca-certificates \
    && rm -rf /var/lib/apt/lists/*

COPY .devcontainer/requirements.txt /tmp/requirements.txt
COPY .devcontainer/spark-defaults.conf /opt/spark-conf/spark-defaults.conf

RUN python -m pip install --upgrade pip \
    && python -m pip install --no-cache-dir -r /tmp/requirements.txt \
    && chmod -R a+rX /opt/spark-conf

USER vscode
WORKDIR /workspaces/py601
