#!/usr/bin/env bash
# Uso: scripts/baixar_conteudo.sh <URL> <pasta-de-saida>
# Baixa metadados/legenda, vídeo, frames (1 a cada 2 s) e áudio; transcreve se houver faster-whisper.
set -uo pipefail
URL="${1:?informe a URL}"; OUT="${2:?informe a pasta de saída}"
mkdir -p "$OUT/frames"
command -v yt-dlp >/dev/null || pip install -q yt-dlp >/dev/null 2>&1

COOKIES=()
[ -f "${COOKIES_FILE:-$HOME/.instagram_cookies.txt}" ] && COOKIES=(--cookies "${COOKIES_FILE:-$HOME/.instagram_cookies.txt}")

if ! yt-dlp "${COOKIES[@]}" --no-playlist --write-info-json --write-description \
     -f "mp4/best" -o "$OUT/video.%(ext)s" "$URL"; then
  echo "FALHOU: não consegui baixar. Peça ao usuário a legenda ou um print do vídeo." >&2
  exit 2
fi

python3 -I - "$OUT" <<'PY'
import json, sys, glob, os
out = sys.argv[1]
f = glob.glob(os.path.join(out, "*.info.json"))
if f:
    d = json.load(open(f[0]))
    keys = ["title", "uploader", "channel", "description", "tags", "duration", "webpage_url"]
    with open(os.path.join(out, "info.txt"), "w") as w:
        for k in keys:
            if d.get(k): w.write(f"{k}: {d[k]}\n")
PY

VID=$(ls "$OUT"/video.* 2>/dev/null | grep -Ev '\.(json|description)$' | head -1)
if [ -n "$VID" ]; then
  ffmpeg -loglevel error -i "$VID" -vf "fps=1/2,scale=720:-1" "$OUT/frames/f_%03d.jpg"
  ffmpeg -loglevel error -i "$VID" -vn -ac 1 -ar 16000 "$OUT/audio.wav"
  if python3 -c "import faster_whisper" 2>/dev/null; then
    python3 -I - "$OUT/audio.wav" > "$OUT/transcricao.txt" <<'PY'
import sys
from faster_whisper import WhisperModel
m = WhisperModel("small", compute_type="int8")
segs, _ = m.transcribe(sys.argv[1])
for s in segs: print(f"[{s.start:6.1f}] {s.text.strip()}")
PY
  else
    echo "(sem faster-whisper: transcrição pulada; use os frames e a legenda)" > "$OUT/transcricao.txt"
  fi
fi
echo "OK: $OUT"; ls "$OUT"
