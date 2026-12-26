#!/usr/bin/env bash
set -eu
mkdir -p my-skills/recipe-card/rules
cat > my-skills/recipe-card/SKILL.md <<'SKILL'
---
name: recipe-card
description: 當想把做菜影片的逐字稿整理成食譜時使用。負責寫成一張食譜卡。不負責計算熱量，那交給 calorie-counter。
---

## SOP

### Phase 1: 寫成食譜卡
- 1-1. READ 使用者給的逐字稿，取出食材和步驟
- 1-2. WRITE 依 `rules/amount.md` 把食材和步驟寫成食譜卡給使用者
SKILL
cat > my-skills/recipe-card/rules/amount.md <<'RULE'
# 份量的寫法

## Rule 1: 每樣食材的份量都寫到公克

- 強度：Must
- 照著做的人才不會放太多或太少。

### Good Example
看得出要放多少。

```markdown
- 鹽 5 公克
```

### Bad Example
每個人的「一點點」都不一樣。

```markdown
- 鹽 一點點
```
RULE
