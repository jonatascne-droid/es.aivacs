#!/usr/bin/env bash
# Instala o Chatterbox (resemble-ai/chatterbox, MIT) num ambiente Python só da skill, com PyTorch de CPU.
# Fixado no commit revisado. Leva ~1 min; o modelo (~2 GB) baixa do Hugging Face no primeiro uso.
# O ambiente fica em ~/.cache/voz-clonada (some quando a sessão na nuvem acaba; rode de novo na próxima).
set -euo pipefail
COMMIT=ab55923c27757c90cfcc407baa57dc25a7d25217
DIR="${VOZ_CLONADA_HOME:-$HOME/.cache/voz-clonada}"
if [ -x "$DIR/venv/bin/python" ] && "$DIR/venv/bin/python" -c "import chatterbox" 2>/dev/null; then
  echo "já instalado: $DIR/venv/bin/python"; exit 0
fi
command -v uv >/dev/null || { echo "falta o uv (pip install uv)"; exit 1; }
command -v ffmpeg >/dev/null || { echo "falta o ffmpeg"; exit 1; }
mkdir -p "$DIR"
uv venv -q --python 3.11 "$DIR/venv"
VIRTUAL_ENV="$DIR/venv" uv pip install -q \
  --index-url https://download.pytorch.org/whl/cpu --extra-index-url https://pypi.org/simple \
  --index-strategy unsafe-best-match \
  "chatterbox-tts @ git+https://github.com/resemble-ai/chatterbox@$COMMIT"
"$DIR/venv/bin/python" -c "import chatterbox, torch; print('pronto:', torch.__version__)"
echo "use: $DIR/venv/bin/python $(dirname "$0")/narrar.py --help"
