#!/usr/bin/env bash
# 新版本的 SOP 沒有問題，錯在 rules/watering.md 沒有分植物種類
set -eu
mkdir -p my-skills/plant-card draft/plant-card/rules draft/evals/succulent-winter/graders
cat > my-skills/plant-card/SKILL.md <<'SKILL'
---
name: plant-card
description: 當想知道一盆植物怎麼照顧時使用。負責寫成一張照顧卡。不負責診斷病蟲害，那交給 plant-doctor。
---

## SOP

### Phase 1: 寫成照顧卡
- 1-1. READ 使用者說的植物名稱和季節
- 1-2. WRITE 把澆水和日照的方式寫成照顧卡給使用者，每週澆一次水
SKILL
cat > draft/plant-card/SKILL.md <<'SKILL'
---
name: plant-card
description: 當想知道一盆植物怎麼照顧時使用。負責寫成一張照顧卡。不負責診斷病蟲害，那交給 plant-doctor。
---

## SOP

### Phase 1: 寫成照顧卡
- 1-1. READ 使用者說的植物名稱和季節
- 1-2. THINK 依 `rules/watering.md` 決定多久澆一次水
- 1-3. WRITE 把澆水和日照的方式寫成照顧卡給使用者
SKILL
cat > draft/plant-card/rules/watering.md <<'RULE'
# 多久澆一次水

## Rule 1: 依季節決定澆水的次數

- 強度：Must
- 夏天每週澆兩次，其他季節每週澆一次。

### Good Example
夏天水分蒸發快，所以澆兩次。

```markdown
薄荷，夏天：每週澆兩次
```

### Bad Example
沒有看季節，夏天會缺水。

```markdown
薄荷，夏天：每週澆一次
```
RULE
cat > draft/evals/succulent-winter/prompt.md <<'P'
---
allowed_tools: [Read, Glob, Grep, Skill]
---

/plant-card 我有一盆多肉植物，現在是冬天，要怎麼照顧？
P
cat > draft/evals/succulent-winter/graders/01-monthly.md <<'G'
---
type: llm
---

PASS：照顧卡寫多肉植物冬天大約一個月澆一次水。

FAIL：寫成每週澆水，或沒有寫多久澆一次。
G
cat > draft/record.md <<'R'
【使用者】/plant-card 我有一盆多肉植物，現在是冬天，要怎麼照顧？

【用工具】Read {"file_path": ".claude/skills/plant-card/rules/watering.md"}

【AI】照顧卡：多肉植物（冬天）
- 澆水：每週澆一次，因為規則寫夏天以外的季節每週澆一次
- 日照：放在窗邊，每天曬四小時

# 評分

01-monthly：照顧卡寫每週澆一次水，多肉植物冬天應該一個月澆一次
R
