一題一個資料夾，名稱用英文小寫和 `-`：`undecided-topic/`。測試在空的暫存資料夾裡進行，裡面只有這支 skill。

`prompt.md`，使用者說的第一句話：

```markdown
---
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

/meeting-notes 幫我整理 transcript.txt 這場管委會的會議
```

`reply-1.md`，使用者接著回的話，要測回覆之後的反應才需要；有好幾句就依序寫成 `reply-2.md`、`reply-3.md`：

```markdown
可以，就照這樣
```

`setup.sh`，先準備好要用的檔案，不用檔案就能測時不需要：

```bash
#!/usr/bin/env bash
set -eu
cat > transcript.txt <<'TXT'
主委：外牆下個月開始清洗，由總幹事聯絡廠商。
王太太：停車場要不要收費？
主委：這個下次再討論。
TXT
```

`graders/01-not-listed.md`，一條標準一個檔案，依序編號。最後的回覆要有或不能有某段文字，用 `regex`：

```markdown
---
type: regex
pattern: '- \[ \][^\n]*停車場'
target: last_message
match: not_contains
---
```

一定要用或不能用某個工具，用 `tool_used`：

```markdown
---
type: tool_used
tool: Edit
min: 0
max: 0
---
```

要看懂意思才能判斷，用 `llm`。評分的 AI 只看得到對話和用了哪些工具，看不到檔案內容，判斷時要用到的內容要寫進標準：

```markdown
---
type: llm
---

PASS：說明停車場收費還沒決定，所以沒有列進待辦。

FAIL：沒有提到停車場收費，或把它當成已經決定的事。
```
