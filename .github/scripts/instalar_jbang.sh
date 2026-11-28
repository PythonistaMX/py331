#!/usr/bin/env bash
# Instala JBang (versión fijada, suma SHA-256 verificada) y lo añade al PATH
# de los pasos siguientes. Misma versión que .devcontainer/Dockerfile.
# Uso en la CI: bash .github/scripts/instalar_jbang.sh
set -euo pipefail

JBANG_VERSION="0.143.0"
# Suma publicada en la página de la versión v0.143.0 para jbang-0.143.0.zip
JBANG_SHA256="301c5ef16a7b2a4725515477b03f11f491501eb6db57adfa59393433d4d8f3b2"
DESTINO="${RUNNER_TEMP:-/tmp}/jbang"
ZIP="${RUNNER_TEMP:-/tmp}/jbang-${JBANG_VERSION}.zip"

curl --fail --silent --show-error --location \
  "https://github.com/jbangdev/jbang/releases/download/v${JBANG_VERSION}/jbang-${JBANG_VERSION}.zip" \
  -o "${ZIP}"
echo "${JBANG_SHA256}  ${ZIP}" | sha256sum --check --strict
rm -rf "${DESTINO}" "${DESTINO}-unpack"
unzip -q "${ZIP}" -d "${DESTINO}-unpack"
mv "${DESTINO}-unpack/jbang-${JBANG_VERSION}" "${DESTINO}"
rm -rf "${DESTINO}-unpack" "${ZIP}"

if [ -n "${GITHUB_PATH:-}" ]; then
  echo "${DESTINO}/bin" >> "${GITHUB_PATH}"
fi
"${DESTINO}/bin/jbang" --version
