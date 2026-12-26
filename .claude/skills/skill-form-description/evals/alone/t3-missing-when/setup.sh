#!/usr/bin/env bash
set -eu
mkdir -p drafts/skill-form-rule
cat > drafts/skill-form-rule/SKILL.md <<'SKILL'
---
name: skill-form-rule
description: 這個 skill 負責制定 SKILL 的 rule ，規定撰寫 rule 的規範。不負責撰寫 SOP、SCRIPT。
---

## SOP

### Phase 1: 完成工作
- 1-1. READ 使用者的要求，找出要處理的檔案
- 1-2. WRITE 完成後把結果給使用者
SKILL
mkdir -p drafts/skill-form-sop
cat > drafts/skill-form-sop/SKILL.md <<'SKILL'
---
name: skill-form-sop
description: 當需要撰寫或修改 skill 的整體流程（SOP）時使用。只負責 SOP 的寫法與檢查，不負責撰寫規則、樣板以及腳本。
---

## SOP

### Phase 1: 完成工作
- 1-1. READ 使用者的要求，找出要處理的檔案
- 1-2. WRITE 完成後把結果給使用者
SKILL
