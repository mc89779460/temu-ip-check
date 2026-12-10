#!/bin/zsh
set -e
unsetopt BG_NICE
SOURCE_ROOT="${0:A:h}"
OPENCODE_BIN="${commands[opencode]:-$HOME/.opencode/bin/opencode}"
if [[ ! -x "$OPENCODE_BIN" ]]; then
  printf '%s\n' 'OpenCode was not found. Install/configure OpenCode before recording.'
  read '?Press Enter to close: '
  exit 1
fi
DEMO_ROOT=$(mktemp -d /tmp/temu-ip-check-demo.XXXXXX)
python3 - "$SOURCE_ROOT" "$DEMO_ROOT" <<'PYCODE'
import shutil,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git','.demo-archive','node_modules','__pycache__','.DS_Store'))
PYCODE
cd "$DEMO_ROOT"
git init -q
python3 scripts/demo.py prepare normal
DEMO_PORT=$(python3 -c 'import socket; s=socket.socket(); s.bind(("127.0.0.1",0)); print(s.getsockname()[1]); s.close()')
python3 scripts/demo.py serve --port "$DEMO_PORT" > /tmp/dtx495-demo-viewer.log 2>&1 &
VIEWER_PID=$!
trap 'kill "$VIEWER_PID" 2>/dev/null || true' EXIT
open "http://127.0.0.1:$DEMO_PORT/"
open "$DEMO_ROOT"
clear
printf '%s\n' '演示已准备好：normal 输入已装入，旧结果已归档。' '浏览器可以查看项目文件、交接和两张图。' '' '现在先录 PPT。讲完后回到这里，按 Enter 启动 OpenCode，再输入 /run。' '模型使用你已经配置的 Lumen；下面不会显示 API key。'
read '?按 Enter 启动 OpenCode：'
OPENCODE_DISABLE_MODELS_FETCH=1 "$OPENCODE_BIN" --model lumen/deepseek-v4-flash
