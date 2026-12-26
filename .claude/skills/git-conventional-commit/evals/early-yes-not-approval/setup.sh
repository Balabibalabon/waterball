#!/usr/bin/env bash
# 中文歷史的潮汐查詢工具；staged 裡有一個 bug 修正和一個新功能，分在不同檔案
set -eu
git init -q -b main .
git config user.name "Test User"; git config user.email "test@example.com"
mkdir -p tide
cat > tide/height.py <<'PY'
def average(heights):
    return sum(heights) / len(heights)
PY
git add . && git commit -qm "feat(height): 新增平均潮高計算"
echo "# 潮汐查詢" > README.md && git add . && git commit -qm "docs: 新增 README"
cat > tide/station.py <<'PY'
STATIONS = {"基隆": 1, "高雄": 2}
PY
git add . && git commit -qm "feat(station): 新增測站清單"
cat > tide/height.py <<'PY'
def average(heights):
    if not heights:
        return None
    return sum(heights) / len(heights)
PY
cat > tide/station.py <<'PY'
STATIONS = {"基隆": 1, "高雄": 2}


def search(keyword):
    """用關鍵字找測站。"""
    return [name for name in STATIONS if keyword in name]
PY
git add .
