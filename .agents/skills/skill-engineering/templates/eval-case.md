一題一個資料夾，名稱用英文小寫和 `-`：`{{題目名稱}}/`。測試在空的暫存資料夾裡進行，裡面只有這支 skill。

`prompt.md`，使用者說的第一句話：

```markdown
---
allowed_tools: [{{這一題會用到的工具；要執行腳本就加上 Bash(uv run *)}}]
---

{{使用者會說的話；用「/skill 名稱」開頭，才能確定用到這支 skill}}
```

`reply-1.md`，使用者接著回的話，要測回覆之後的反應才需要；有好幾句就依序寫成 `reply-2.md`、`reply-3.md`：

```markdown
{{使用者接著會回的話}}
```

`setup.sh`，先準備好要用的檔案，不用檔案就能測時不需要：

```bash
#!/usr/bin/env bash
set -eu
{{建立檔案的指令}}
```

`graders/01-{{標準名稱}}.md`，一條標準一個檔案，依序編號。最後的回覆要有或不能有某段文字，用 `regex`：

```markdown
---
type: regex
pattern: '{{要找的文字}}'
target: last_message
match: {{要出現寫 contains，不能出現寫 not_contains}}
---
```

一定要用或不能用某個工具，用 `tool_used`：

```markdown
---
type: tool_used
tool: {{工具名稱}}
min: {{最少幾次}}
max: {{最多幾次}}
---
```

要看懂意思才能判斷，用 `llm`。評分的 AI 只看得到對話和用了哪些工具，看不到檔案內容，判斷時要用到的內容要寫進標準：

```markdown
---
type: llm
---

PASS：{{看到什麼算通過}}

FAIL：{{看到什麼算沒過}}
```
