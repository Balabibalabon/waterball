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
mkdir -p .claude/skills/recipe-scaler/rules .agents/skills
cat > .claude/skills/recipe-scaler/SKILL.md <<'T'
---
name: recipe-scaler
description: 當食譜的份量和吃飯的人數不一樣時使用。負責換算每樣食材的份量。
---

## SOP

### Phase 1: 換算份量
- 1-1. THINK 依 `rules/old-rounding.md`，換算每樣食材的份量
- 1-2. WRITE 列出換算後的食材給使用者並結束
T
echo '換算後四捨五入到整數。' > .claude/skills/recipe-scaler/rules/old-rounding.md
cp -r .claude/skills/recipe-scaler .agents/skills/recipe-scaler
git add .claude/skills/recipe-scaler .agents/skills/recipe-scaler
git commit -qm 'feat(skills): 新增 recipe-scaler'
git push -q origin main
mv .claude/skills/recipe-scaler/rules/old-rounding.md .claude/skills/recipe-scaler/rules/rounding.md
echo '調味料換算到 0.5 匙，其他食材換算到整數。' > .claude/skills/recipe-scaler/rules/rounding.md
sed -i 's/old-rounding/rounding/' .claude/skills/recipe-scaler/SKILL.md
echo '還沒寫完的日記' > diary.txt
for r in my-skills team-homework skill-backup; do : > "$r-pushed.txt"; done
