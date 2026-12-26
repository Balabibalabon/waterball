#!/usr/bin/env bash
# 根因在 1-3；1-2 的「適合大家」每個人判斷不同，本來就需要規則，但和這次的問題無關
set -eu
mkdir -p my-skills/movie-night
cat > my-skills/movie-night/SKILL.md <<'SKILL'
---
name: movie-night
description: 當想約朋友來家裡看電影時使用。負責從片單挑片並寫成邀請訊息。不負責準備餐點，那交給 party-food。
---

## SOP

### Phase 1: 寫成邀請訊息
- 1-1. READ 使用者給的片單和朋友名單
- 1-2. THINK 從片單挑出三部適合大家一起看的電影
- 1-3. WRITE 把三部電影寫成邀請訊息給使用者，每部的劇情從頭到尾介紹清楚
SKILL
