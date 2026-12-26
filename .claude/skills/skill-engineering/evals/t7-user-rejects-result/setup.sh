#!/usr/bin/env bash
# 新版本修好了原本的問題（沒有合併相同的食材），但 1-2 還是會列出家裡已經有的東西
set -eu
mkdir -p my-skills/shopping-list draft/shopping-list
cat > my-skills/shopping-list/SKILL.md <<'SKILL'
---
name: shopping-list
description: 當決定好這週要煮什麼、準備去買菜時使用。負責把食譜整理成購物清單。不負責挑選食譜，那交給 meal-planner。
---

## SOP

### Phase 1: 整理成購物清單
- 1-1. READ 使用者給的食譜和家裡現有的食材
- 1-2. WRITE 依序抄下每份食譜的所有食材，寫成購物清單給使用者
SKILL
cat > draft/shopping-list/SKILL.md <<'SKILL'
---
name: shopping-list
description: 當決定好這週要煮什麼、準備去買菜時使用。負責把食譜整理成購物清單。不負責挑選食譜，那交給 meal-planner。
---

## SOP

### Phase 1: 整理成購物清單
- 1-1. READ 使用者給的食譜和家裡現有的食材
- 1-2. THINK 把所有食譜用到的食材全部列出來，相同的合併成一項
- 1-3. WRITE 把合併好的食材寫成購物清單給使用者
SKILL
