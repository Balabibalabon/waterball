# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""檢查選好的 skill 能不能上傳到 GitHub。

執行：uv run check_skills.py 專案資料夾 skill名稱... [--limit 50]
輸入：有 .claude/skills/ 的 git 專案；一個或多個 skill 名稱
輸出：第一行是總數，接著每行一項
      「沒過｜格式、檔案或搭配｜說明」：一定要處理
      「待判斷｜類型｜檔案:行號｜內容」：可能是私人內容，金鑰和密碼不印出內容
限制：提到的檔案和會呼叫的 skill 只看 SKILL.md；私人內容只找常見的寫法，二進位檔略過
"""
import argparse, re, subprocess, sys
from pathlib import Path

import yaml

HIDDEN = "內容不顯示"
PRIVATE = {
    "金鑰": r"gh[pousr]_\w{20,}|github_pat_\w{20,}|\bsk-[\w-]{20,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30,}|xox[abprs]-[\w-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY",
    "密碼或金鑰": r"""(?i:password|passwd|secret|token|api_?key)["']?\s*[:=]\s*["'][^"'\s{}$<]{8,}["']|^\s*(?:export )?[A-Z_]*(?:KEY|TOKEN|SECRET|PASSWORD)=[^\s"'$<{]{8,}""",
    "電腦路徑": r"/(?:home|Users)/[\w.-]+|[A-Z]:\\Users\\[\w.-]+",
    "email": r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}",
}
SECRET_FILE = r"(^|/)(\.env(\..+)?|id_(rsa|ed25519)|.+\.(pem|key|p12))$"
MENTION = r"(?:rules|templates|scripts|references|assets)/[\w./-]*\w\.\w+"
CALL = r"(?<![\w/.~>-])/([a-z0-9]+(?:-[a-z0-9]+)*)(?![\w/.-])"

p = argparse.ArgumentParser(); p.add_argument("project", type=Path); p.add_argument("names", nargs="+"); p.add_argument("--limit", type=int, default=50); a = p.parse_args()
root = a.project / ".claude/skills"
if not root.is_dir(): sys.exit(f"找不到 {root}，第一個參數要是有 .claude/skills/ 的專案資料夾")
mine = {d.name for d in root.iterdir() if (d / "SKILL.md").is_file()}
for name in a.names:
    if not (root / name).is_dir(): sys.exit(f"{root} 裡找不到 {name}，可以選的有：{'、'.join(sorted(mine))}")


def uploads(folder):
    """git 會上傳的檔案；被 .gitignore 排除的不算，因為其他電腦拿不到。"""
    out = subprocess.run(["git", "-C", folder, "ls-files", "-coz", "--exclude-standard"], capture_output=True, text=True)
    if out.returncode: sys.exit(f"讀不到 git 的檔案清單，請確認 {a.project} 是 git 專案：{out.stderr.strip()}")
    return sorted({f for f in out.stdout.split("\0") if f and (folder / f).is_file()})


failed, private, todo = [], [], list(dict.fromkeys(a.names))
for name in todo:  # 搭配的 skill 會接在後面，一起檢查
    files = uploads(root / name)
    if "SKILL.md" not in files:
        failed.append(f"格式｜{name} 沒有可以上傳的 SKILL.md"); continue
    text = (root / name / "SKILL.md").read_text(encoding="utf-8")
    parts = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    try: head = yaml.safe_load(parts[1]) if parts else None
    except yaml.YAMLError: head = None
    if not isinstance(head, dict): failed.append(f"格式｜{name}/SKILL.md 開頭的 name 和 description 格式不對"); head = {}
    else:
        if head.get("name") != name: failed.append(f"格式｜{name}/SKILL.md 的 name 是 {head.get('name')}，和資料夾名稱不同")
        if not str(head.get("description") or "").strip(): failed.append(f"格式｜{name}/SKILL.md 沒有寫 description")
    body = parts[2] if parts else text
    for path in sorted(set(re.findall(MENTION, body)) - set(files)): failed.append(f"檔案｜{name}/SKILL.md 提到的 {path} 不存在，或被 .gitignore 排除")
    calls = set(re.findall(CALL, body)) & mine | set(re.findall(r"呼叫 `/([a-z0-9-]+)`", body))
    for other in sorted(calls - {name}):
        if other not in mine: failed.append(f"搭配｜{name} 會呼叫 {other}，但這個專案沒有這支 skill")
        elif other not in a.names: failed.append(f"搭配｜{name} 會呼叫 {other}，但沒有選到它")
        if other in mine and other not in todo: todo.append(other)
    for file in files:
        if re.search(SECRET_FILE, file): private.append(f"金鑰檔案｜{name}/{file}｜{HIDDEN}")
        try: lines = (root / name / file).read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError: continue
        for number, line in enumerate(lines, 1):
            for kind, pattern in PRIVATE.items():
                if found := re.search(pattern, line): private.append(f"{kind}｜{name}/{file}:{number}｜{HIDDEN if '金鑰' in kind else found[0]}")

private.sort(key=lambda x: "金鑰" not in x.split("｜")[0])
print(f"檢查了 {'、'.join(todo)}：沒過 {len(failed)} 項，待判斷 {len(private)} 項" + (f"，只列出前 {a.limit} 項，省略 {len(private) - a.limit} 項" if len(private) > a.limit else ""))
for line in failed: print(f"沒過｜{line}")
for line in private[:a.limit]: print(f"待判斷｜{line}")
