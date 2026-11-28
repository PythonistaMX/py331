#!/bin/bash
# Detiene el servidor Unity Catalog OSS arrancado con iniciar_uc.sh.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DIR="${UC_HOME:-$ROOT/uc-server}"
PIDFILE="$DIR/uc.pid"

if [ ! -f "$PIDFILE" ]; then
  echo "No hay pid de Unity Catalog (¿no estaba en marcha?)."
  exit 0
fi

pid="$(cat "$PIDFILE")"
if kill -0 "$pid" 2>/dev/null; then
  kill "$pid" 2>/dev/null || true
  for _ in $(seq 1 10); do
    kill -0 "$pid" 2>/dev/null || break
    sleep 1
  done
  if kill -0 "$pid" 2>/dev/null; then
    kill -9 "$pid" 2>/dev/null || true
  fi
  echo "Unity Catalog detenido (pid $pid)."
else
  echo "El proceso $pid ya no existía."
fi
rm -f "$PIDFILE"
