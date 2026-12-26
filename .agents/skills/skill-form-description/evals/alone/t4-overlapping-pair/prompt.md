---
max_turns: 20
timeout_seconds: 240
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

/skilltest:skill-form-description 改好 drafts/ 裡 skill-form-template 和 skill-derive-template 的 description，直接寫進檔案。form 是在要寫或修改樣板檔的時候用，只管一份樣板怎麼寫。derive 是在 SOP 的某一步每次產出的格式都不一樣的時候用，負責選出那一步、決定樣板要放什麼，再把樣板接回那一步。兩支都不管規則和腳本，也都還沒測過。
