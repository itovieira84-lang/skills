#!/usr/bin/env bash
# Testes funcionais das skills instaladas no workspace Moving Health.
# Usa apenas dados fictícios (tests/fixtures) e um vídeo sintético gerado na hora
# (barras de cor + tom de 440 Hz). Nenhum teste envia dados a serviços externos.
#
# Uso: bash tests/run_functional_tests.sh   (a partir de movinghealth-workspace/)
# Requisitos: python3 (com pandas para os testes de dados), ffmpeg/ffprobe para os de vídeo.
set -u
cd "$(dirname "$0")/.."
S=.claude/skills
OUT=$(mktemp -d)
PASS=0; FAIL=0; SKIP=0
ok()   { echo "PASS  $1"; PASS=$((PASS+1)); }
bad()  { echo "FAIL  $1"; FAIL=$((FAIL+1)); }
skip() { echo "SKIP  $1 ($2)"; SKIP=$((SKIP+1)); }
run()  { # nome, comando...
  local n="$1"; shift
  if "$@" >"$OUT/$n.log" 2>&1; then ok "$n"; else bad "$n (ver $OUT/$n.log)"; tail -5 "$OUT/$n.log"; fi
}
PY="python3 -I"

# 1. Estrutura: toda skill tem SKILL.md com name == pasta e description de 1 a 1024 caracteres;
#    todo agente tem name e description.
run estrutura-skills-e-agentes $PY tests/validate_structure.py

# 2. Política: nenhum arquivo de publicação automática instalado.
if [ ! -e "$S/video-to-shorts-skill/scripts/upload_parts.py" ]; then ok politica-sem-upload-automatico; else bad politica-sem-upload-automatico; fi

# 3. Dados (nimrodfisher/data-analytics-skills), dados fictícios.
if $PY -c "import pandas" 2>/dev/null; then
  # funnel, time-series, ab-test e segmentation: funções importadas e resultados conferidos.
  run data-skills-funcoes $PY tests/test_data_skills.py
  run data-quality-duplicates $PY $S/data-quality-audit/scripts/duplicate_finder.py --input tests/fixtures/leads_ficticios.csv --key lead_id
  run data-quality-nulls   $PY $S/data-quality-audit/scripts/null_counter.py --input tests/fixtures/leads_ficticios.csv
  run analysis-qa-checklist $PY $S/analysis-qa-checklist/scripts/qa_runner.py --input tests/fixtures/leads_ficticios.csv
else
  skip dados "pandas ausente"
fi

# 4. Conversion tracking: autoteste do próprio upstream (receitas x snippets).
run conversion-tracking $PY $S/conversion-tracking/scripts/check_recipes.py

# 5. Vídeo: vídeo sintético, sem pessoas, sem dados reais.
if command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null; then
  V="$OUT/sintetico.mp4"
  ffmpeg -v error -y -f lavfi -i testsrc2=size=1280x720:rate=30:duration=8 \
    -f lavfi -i sine=frequency=440:duration=8 -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest "$V"
  run video-understanding $PY $S/video-understanding/scripts/video_evidence.py "$V" --output "$OUT/vu" --ocr off --asr off --analyze-audio
  run reel-to-script-video-eyes $PY $S/instagram-reel-to-script/scripts/video-eyes.py "$V" --out "$OUT/eyes" --no-transcript --no-ocr
  run video-qa-probe $PY $S/video-qa/scripts/probe.py "$V" --expect-width 1280 --expect-height 720 --expect-fps 30
  run platform-export-dry-run $PY $S/platform-export/scripts/export_platforms.py "$V" --targets vertical,linkedin --out "$OUT/exp" --dry-run
  # Transcrição a partir de legenda fictícia (modo local --from, nada sai da máquina).
  printf '1\n00:00:00,500 --> 00:00:03,500\nEsta é uma frase fictícia de teste.\n\n2\n00:00:03,800 --> 00:00:07,500\nOutra frase fictícia para conferir a legenda.\n' > "$OUT/sintetico.srt"
  run video-to-shorts-transcribe $PY $S/video-to-shorts-skill/scripts/transcribe.py "$V" --from "$OUT/sintetico.srt" --out "$OUT/work"
  printf '{"video": "%s", "clips": [{"id": "01", "start": 0.5, "end": 7.5, "hook": "Gancho fictício", "reframe": "center", "snap": false}]}' "$V" > "$OUT/clips.json"
  if $PY -c "import PIL" 2>/dev/null; then
    run video-to-shorts-make $PY $S/video-to-shorts-skill/scripts/make_shorts.py "$OUT/clips.json" --transcript "$OUT/work/transcript.json" --out "$OUT/shorts"
  else
    skip video-to-shorts-make "Pillow ausente"
  fi
else
  skip video "ffmpeg ausente"
fi

echo
echo "Resultado: $PASS passaram, $FAIL falharam, $SKIP ignorados. Logs: $OUT"
[ "$FAIL" -eq 0 ]
