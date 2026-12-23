#!/bin/bash
# 사용: bash deploy.sh <notes 저장소 경로>  (이 스크립트가 있는 폴더 = 원본 폴더)
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"; REPO="$1"
python3 "$SRC/gen.py"
cd "$REPO"
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name .gitignore ! -name _src -exec rm -rf {} +
cp -r "$SRC/build/." .
mkdir -p _src
if [ "$(cd _src && pwd)" != "$SRC" ]; then
for f in gen.py notes_data.py videos_data.py qa_extra.py qa_extra2.py qa_extra3.py loc_qa.py q_names.py boards.py style.css mark_gold.png mark_light.png README.md deploy.sh preview.html; do cp "$SRC/$f" _src/; done
mkdir -p _src/caps _src/figs; cp "$SRC"/caps/*.jpg _src/caps/; cp "$SRC"/figs/*.jpg _src/figs/
fi
git add -A
git commit -qm "${2:-update notes}" && git push -q origin main
