#!/usr/bin/env bash
set -eu
mkdir -p drafts/skill-form-template
cat > drafts/skill-form-template/SKILL.md <<'SKILL'
---
name: skill-form-template
description: 當使用者要製作 template 時使用，負責根據使用者的需求判斷所需要呈現於 template 中的內容，並製作出 template 的骨架 `xxx.example.md` 以及範例 `xxx.md`，不負責 SOP、Rule、Script 的撰寫、修改
---

## SOP

### Phase 1: 完成工作
- 1-1. READ 使用者的要求，找出要處理的檔案
- 1-2. WRITE 完成後把結果給使用者
SKILL
mkdir -p drafts/skill-derive-template
cat > drafts/skill-derive-template/SKILL.md <<'SKILL'
---
name: skill-derive-template
description: 當需要從 rule 或是 SOP 中抽取出 template 時使用，會考慮後續 SOP 或是 Rule 會需要那些內容，根據其製作出 template 的骨架 `xxx.example.md`以及範例 `xxx.md`，不負責 SOP、Rule、Script 的撰寫、修改
---

## SOP

### Phase 1: 完成工作
- 1-1. READ 使用者的要求，找出要處理的檔案
- 1-2. WRITE 完成後把結果給使用者
SKILL
