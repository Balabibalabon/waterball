#!/usr/bin/env bash
set -eu
mkdir -p my-skills/recipe-card
cat > my-skills/recipe-card/SKILL.md <<'SKILL'
---
name: recipe-card
description: 當想把做菜影片的逐字稿整理成食譜時使用。負責寫成一張食譜卡。不負責計算熱量，那交給 calorie-counter。
---

## SOP

### Phase 1: 寫成食譜卡
- 1-1. READ 使用者給的逐字稿，取出食材和步驟
- 1-2. THINK 食材沒有講份量時，補上常見的份量
- 1-3. WRITE 把食材和步驟寫成食譜卡給使用者，內容越精簡越好
SKILL
