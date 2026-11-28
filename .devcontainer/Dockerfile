FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

USER root

# JBang necesita JDK (no basta el JRE). Se retira el repo de Yarn de la imagen
# base, cuya clave pública está caducada y hace fallar apt-get update.
ARG JBANG_VERSION=0.143.0
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH="${JAVA_HOME}/bin:/opt/jbang/bin:${PATH}"
ENV SPARK_EXTRA_JARS_DIR=/opt/spark-jars
ENV SPARK_CONF_DIR=/opt/spark-conf
ENV PYSPARK_PYTHON=python
ENV PYSPARK_DRIVER_PYTHON=python
ENV JBANG_DIR=/opt/jbang-home
ENV UC_URI=http://localhost:8080
ENV UC_CATALOG=unity
ENV UC_AUTH_TYPE=static
# Marcador documentado por Unity Catalog cuando la autorización está desactivada; no es un secreto.
ENV UC_TOKEN=not-used

RUN rm -f /etc/apt/sources.list.d/yarn.list \
    && apt-get update \
    && apt-get install -y --no-install-recommends openjdk-17-jdk-headless curl ca-certificates unzip \
    && rm -rf /var/lib/apt/lists/*

COPY .devcontainer/requirements.txt /tmp/requirements.txt
COPY .devcontainer/spark-defaults.conf /opt/spark-conf/spark-defaults.conf
COPY .devcontainer/fetch-jars.sh /tmp/fetch-jars.sh

RUN python -m pip install --upgrade pip \
    && python -m pip install --no-cache-dir -r /tmp/requirements.txt \
    && chmod +x /tmp/fetch-jars.sh \
    && /tmp/fetch-jars.sh \
    && curl -fsSL "https://github.com/jbangdev/jbang/releases/download/v${JBANG_VERSION}/jbang-${JBANG_VERSION}.zip" -o /tmp/jbang.zip \
    && unzip -q /tmp/jbang.zip -d /tmp/jbang-unpack \
    && mv /tmp/jbang-unpack/jbang-${JBANG_VERSION} /opt/jbang \
    && mkdir -p /opt/jbang-home \
    && chmod -R a+rX /opt/spark-jars /opt/spark-conf /opt/jbang \
    && chmod -R a+rwX /opt/jbang-home \
    && jbang --quiet io.unitycatalog:unitycatalog-server:0.7.0 --version \
    && chmod -R a+rwX /opt/jbang-home \
    && rm -rf /tmp/cs /tmp/jars-fetched.txt /tmp/jbang.zip /tmp/jbang-unpack

# /usr/local/bin sobrevive a shells de login que reescriben PATH.
RUN ln -sf /opt/jbang/bin/jbang /usr/local/bin/jbang

USER vscode
WORKDIR /workspaces/py701
