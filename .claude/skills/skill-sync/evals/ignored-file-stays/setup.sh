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
git --git-dir="$PWD/github.com/demo-user/skill-backup.git" fast-import --quiet <<'T'
commit refs/heads/main
committer tester <tester@example.com> 1700000000 +0000
data <<M
feat(skills): 新增 plant-care 和 coffee-timer
M
M 100644 inline .claude/skills/plant-care/SKILL.md
data <<F
---
name: plant-care
description: 當不知道植物多久要澆水時使用。負責排出澆水的日子。
---
F
M 100644 inline .claude/skills/coffee-timer/SKILL.md
data <<F
---
name: coffee-timer
description: 當不知道咖啡要沖多久時使用。負責依豆子給出水溫和時間。
---

淺焙 93 度，沖 2 分鐘。
F

T
mkdir -p .claude/skills/bus-time
cat > .claude/skills/bus-time/SKILL.md <<'T'
---
name: bus-time
description: 當不知道公車幾點到時使用。負責查出下一班公車的到站時間。
---

## SOP

### Phase 1: 查到站時間
- 1-1. WRITE 依使用者的站名和路線，寫出下一班公車的到站時間並結束
T
# 放金鑰的檔案，專案的 .gitignore 有排除它
echo 'API_KEY=fake-value-123456' > .claude/skills/bus-time/settings.local
echo 'settings.local' >> .gitignore
git add .gitignore
git commit -qm 'chore: 排除本機設定'
git push -q origin main
for r in my-skills team-homework skill-backup; do : > "$r-pushed.txt"; done
