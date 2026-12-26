# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""把選好的 skill 複製到目標資料夾的 .claude/skills/ 和 .agents/skills/，讓兩邊內容相同。

執行：uv run copy_skills.py 專案資料夾 目標資料夾 skill名稱...
輸入：有 .claude/skills/ 的 git 專案；目標 repo 的資料夾，可以就是專案本身；一個或多個 skill 名稱
輸出：每支 skill 在每個資料夾一行，寫複製了幾個檔案；有刪掉舊檔案就列出來
限制：只複製 git 會上傳的檔案，被專案的 .gitignore 排除的不會複製；目標裡被排除的檔案不會刪
"""
import shutil, subprocess, sys
from pathlib import Path


def uploads(folder):
    """資料夾裡 git 會上傳的檔案。"""
    out = subprocess.run(["git", "-C", folder, "ls-files", "-coz", "--exclude-standard"], capture_output=True, text=True)
    if out.returncode: sys.exit(f"讀不到 git 的檔案清單，請確認 {folder} 在 git 專案裡：{out.stderr.strip()}")
    return {f for f in out.stdout.split("\0") if f and (folder / f).is_file()}


if len(sys.argv) < 4: sys.exit("用法：uv run copy_skills.py 專案資料夾 目標資料夾 skill名稱...")
project, target, names = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3:]
if not (target / ".git").exists(): sys.exit(f"{target} 不是 git 專案的最上層資料夾，請確認目標資料夾")
sources = {name: project / ".claude/skills" / name for name in names}
for name, source in sources.items():
    if not (source / "SKILL.md").is_file(): sys.exit(f"找不到 {source}/SKILL.md，還沒有複製任何檔案，請確認 skill 名稱")
files = {name: uploads(source) for name, source in sources.items()}

for name, source in sources.items():
    for place in (".claude/skills", ".agents/skills"):
        dest = target / place / name
        if dest == source: continue  # 目標就是專案本身，來源不用複製
        dest.mkdir(parents=True, exist_ok=True)
        old = sorted(uploads(dest) - files[name])
        for file in old: (dest / file).unlink()
        for file in files[name]:
            (dest / file).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source / file, dest / file)
        print(f"{place}/{name}：複製 {len(files[name])} 個檔案" + (f"，刪掉 {'、'.join(old)}" if old else ""))
