#!/usr/bin/env bash
# 中文歷史的氣溫紀錄工具；staged 只有一個 bug 修正，不需要拆
set -eu
git init -q -b main .
git config user.name "Test User"; git config user.email "test@example.com"
mkdir -p weather
cat > weather/report.py <<'PY'
def highest(temps):
    return max(temps)
PY
git add . && git commit -qm "feat(report): 新增當日最高溫"
echo "# 氣溫紀錄" > README.md && git add . && git commit -qm "docs: 新增 README"
cat > weather/report.py <<'PY'
def highest(temps):
    if not temps:
        return None
    return max(temps)
PY
git add .
