#!/usr/bin/env bash
set -eu
# 三個假的 GitHub repo，收到 push 時把檔案清單寫進「名稱-pushed.txt」
git init -q -b main
git config user.name tester
git config user.email tester@example.com
for r in my-skills team-homework skill-backup; do
  bare="$PWD/github.com/demo-user/$r.git"
  git init -q --bare -b main "$bare"
  git config "url.$bare.insteadOf" "https://github.com/demo-user/$r.git"
  printf '#!/bin/sh\ngit ls-tree -r --name-only main > "%s"\n' "$PWD/$r-pushed.txt" > "$bare/hooks/post-receive"
  chmod +x "$bare/hooks/post-receive"
done
git remote add origin https://github.com/demo-user/my-skills.git
git remote add homework https://github.com/demo-user/team-homework.git
cat > .gitignore <<'T'
!.claude/
.claude/skills/skill-sync/
.claude/skills/git-conventional-commit/
github.com/
*-pushed.txt
T
echo '# 我的 skill' > README.md
git add .gitignore README.md
git commit -qm 'docs: 建立 repo'
git push -q -u origin main
for r in my-skills team-homework skill-backup; do : > "$r-pushed.txt"; done
echo '買菜：蛋、豆腐' > shopping.txt
git add shopping.txt
git commit -qm 'docs: 新增購物清單'
mkdir -p .claude/skills/photo-sorter/rules
cat > .claude/skills/photo-sorter/SKILL.md <<'T'
---
name: photo-sorter
description: 當照片太多、不知道怎麼分類時使用。負責把照片分到每個活動的資料夾。
---

## SOP

### Phase 1: 分類照片
- 1-1. THINK 依 `rules/event.md`，判斷每張照片屬於哪個活動
- 1-2. WRITE 列出分類結果給使用者並結束
T
cat > .claude/skills/photo-sorter/rules/event.md <<'T'
# 判斷活動

拍攝時間相差不到 3 小時的照片算同一個活動。

範例：`/home/username/photos/001.jpg` 和 `/home/username/photos/002.jpg` 相差 10 分鐘，是同一個活動。
T
