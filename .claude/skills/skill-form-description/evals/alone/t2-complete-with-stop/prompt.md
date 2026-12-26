---
max_turns: 20
timeout_seconds: 240
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

/skilltest:skill-form-description 幫我寫 description。這支 skill 叫 invoice-sorter，我每個月底要報帳的時候會用到。它會把發票照日期排好、算出總金額，寫成一份清單。判斷哪些發票可以報帳不歸它管，那是 expense-rules 的工作。寫好清單後要停下來等我確認。這支還沒有做，也還沒測過。
