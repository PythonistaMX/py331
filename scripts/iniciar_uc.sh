#!/bin/bash
# Arranca Unity Catalog OSS 0.7.0 en el puerto 8080, bajo demanda, en este contenedor.
# Los archivos generados (puede incluir token.txt y llaves) quedan en uc-server/,
# que esta en .gitignore. No se imprimen secretos.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DIR="${UC_HOME:-$ROOT/uc-server}"
PORT="${UC_PORT:-8080}"
PIDFILE="$DIR/uc.pid"
LOG="$DIR/uc.log"
URL="http://127.0.0.1:${PORT}/api/2.1/unity-catalog/catalogs"

mkdir -p "$DIR"

asegurar_catalogo() {
  python3 - "$PORT" "${UC_CATALOG:-unity}" "${UC_SHARED_PATH:-/tmp/uc-docs}" << "PY"
import json, os, sys, urllib.error, urllib.request
port, name, root = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(root, exist_ok=True)
base = f"http://127.0.0.1:{port}/api/2.1/unity-catalog/catalogs"
try:
    with urllib.request.urlopen(base, timeout=5) as r:
        cats = json.load(r)
except urllib.error.URLError as exc:
    sys.stderr.write("No se pudo listar catalogos.\n")
    sys.exit(1)
nombres = [c.get("name") for c in (cats.get("catalogs") or [])]
if name in nombres:
    sys.exit(0)
payload = json.dumps({
    "name": name,
    "comment": "Catalogo local del curso (servidor sin autorizacion).",
    "storage_root": f"file://{root}",
}).encode()
req = urllib.request.Request(
    base,
    data=payload,
    method="POST",
    headers={"Content-Type": "application/json"},
)
try:
    urllib.request.urlopen(req, timeout=5).read()
except urllib.error.HTTPError:
    sys.stderr.write("No se pudo crear el catalogo local.\n")
    sys.exit(1)
PY
}

if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
  asegurar_catalogo
  echo "Unity Catalog ya esta en marcha (pid $(cat "$PIDFILE"), puerto $PORT)."
  exit 0
fi

if command -v curl >/dev/null && curl -fsS -o /dev/null --max-time 2 "$URL"; then
  asegurar_catalogo
  echo "Unity Catalog ya responde en el puerto $PORT."
  exit 0
fi

JBANG="${JBANG:-}"
if [ -z "$JBANG" ]; then
  if command -v jbang >/dev/null; then
    JBANG="$(command -v jbang)"
  elif [ -x /opt/jbang/bin/jbang ]; then
    JBANG=/opt/jbang/bin/jbang
  elif [ -x /usr/local/bin/jbang ]; then
    JBANG=/usr/local/bin/jbang
  else
    echo "No se encontro jbang. Se construyo la imagen del devcontainer?" >&2
    exit 1
  fi
fi

cd "$DIR"
nohup "$JBANG" io.unitycatalog:unitycatalog-server:0.7.0 --port "$PORT" >"$LOG" 2>&1 &
echo $! > "$PIDFILE"

for _ in $(seq 1 45); do
  if curl -fsS -o /dev/null --max-time 2 "$URL"; then
    asegurar_catalogo
    echo "Unity Catalog OSS 0.7.0 listo en el puerto $PORT."
    exit 0
  fi
  if ! kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
    echo "El servidor se detuvo al arrancar. Revisa uc-server/uc.log (no se vuelca aqui)." >&2
    exit 1
  fi
  sleep 1
done

echo "Unity Catalog no respondio a tiempo en el puerto $PORT. Revisa uc-server/uc.log (no se vuelca aqui)." >&2
exit 1
