#!/bin/bash
# Hornea en la imagen los JAR de Delta 4.3.1 y del conector UC 0.7.0 para Spark 4.1.
set -euo pipefail

DEST="${SPARK_EXTRA_JARS_DIR:-/opt/spark-jars}"
mkdir -p "$DEST"

CS_VERSION="2.1.24"
CS_URL="https://github.com/coursier/coursier/releases/download/v${CS_VERSION}/cs-x86_64-pc-linux.gz"
curl -fsSL "$CS_URL" | gzip -d > /tmp/cs
chmod +x /tmp/cs

/tmp/cs fetch \
  "io.delta:delta-spark_4.1_2.13:4.3.1" \
  "io.unitycatalog:unitycatalog-spark_4.1_2.13:0.7.0" \
  > /tmp/jars-fetched.txt

copied=0
skipped=0
while IFS= read -r jar; do
  [ -f "$jar" ] || continue
  base="$(basename "$jar")"
  case "$base" in
    spark-*.jar|scala-library-*.jar|scala-reflect-*.jar|scala-compiler-*.jar)
      skipped=$((skipped + 1))
      continue
      ;;
  esac
  cp -n "$jar" "$DEST/$base"
  copied=$((copied + 1))
done < /tmp/jars-fetched.txt

find "$DEST" -maxdepth 1 -type f -name '*.jar' -printf '%f\n' | sort > "$DEST/MANIFEST.txt"
echo "JAR copiados a $DEST: $copied (omitidos Spark/Scala provistos: $skipped)"
cat "$DEST/MANIFEST.txt"
