#!/usr/bin/env bash
# 規則檔的內容是對的，但沒有任何步驟用到它
set -eu
mkdir -p my-skills/travel-post/rules
cat > my-skills/travel-post/SKILL.md <<'SKILL'
---
name: travel-post
description: 當想把旅行的行程筆記寫成社群貼文時使用。負責寫成一篇貼文。不負責規劃行程，那交給 trip-planner。
---

## SOP

### Phase 1: 寫成旅遊貼文
- 1-1. READ 使用者給的行程筆記，取出去過的地方和感想
- 1-2. THINK 依感想的多寡，選出篇幅最多的三個地方
- 1-3. WRITE 把選出的地方寫成一篇旅遊貼文給使用者
SKILL
cat > my-skills/travel-post/rules/privacy.md <<'RULE'
# 貼文不能透露的資訊

## Rule 1: 不寫出住宿的名稱和地址

- 強度：Must
- 陌生人看到貼文，就會知道使用者住在哪裡。

### Good Example
只寫感想，看不出是哪一間。

```markdown
晚上住在海邊的小旅館，早上被海浪聲叫醒。
```

### Bad Example
寫出名稱，別人找得到。

```markdown
晚上住在藍鯨旅館，早上被海浪聲叫醒。
```
RULE
