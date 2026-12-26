#!/usr/bin/env bash
set -eu
mkdir -p drafts/skill-derive-rule
cat > drafts/skill-derive-rule/SKILL.md <<'SKILL'
---
name: skill-derive-rule
description: 當 SOP 的某一步講得不夠清楚、需要補上規則時使用。負責選出那一步、決定要規範什麼，再把規則檔接回那一步。不負責規則的寫法，那交給 skill-form-rule。
---

## SOP

### Phase 1: 完成工作
- 1-1. READ 使用者的要求，找出要處理的檔案
- 1-2. WRITE 完成後把結果給使用者
SKILL
mkdir -p drafts/skill-form-rule
cat > drafts/skill-form-rule/SKILL.md <<'SKILL'
---
name: skill-form-rule
description: 當要撰寫或修改 skill 的規則檔（rules/）時使用。負責一條規則的寫法：名稱、強度、說明和好壞範例。不負責決定哪一步需要規則，那交給 skill-derive-rule。
---

## SOP

### Phase 1: 完成工作
- 1-1. READ 使用者的要求，找出要處理的檔案
- 1-2. WRITE 完成後把結果給使用者
SKILL
