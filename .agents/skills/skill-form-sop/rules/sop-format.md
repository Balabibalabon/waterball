# SOP 的格式規範

## Rule 1: SOP 裡只有 Phase 和步驟

- 強度：Must
- 背景、理由、摘要都不放進來。

### Good Example
標題底下直接是 Phase 和步驟。

```markdown
## SOP

### Phase 1: 寫出 PR 說明
- 1-1. READ `git diff`，找出這次改了哪些行為
- 1-2. WRITE 依找到的改動寫出 PR 說明
```

### Bad Example
同一份 SOP 多放了背景和摘要。

```markdown
## SOP

背景：審查的人常常看不出 PR 改了什麼，所以需要這份流程。

### Phase 1: 寫出 PR 說明
- 1-1. READ `git diff`，找出這次改了哪些行為
- 1-2. WRITE 依找到的改動寫出 PR 說明

摘要：先看改動，再寫說明。
```

## Rule 2: Phase 寫成 `### Phase N: 標題`，標題寫這個階段要完成的事

- 強度：Must
- `N` 是 Phase 的數字。

### Good Example
格式正確，看標題就知道這個階段要完成什麼。

```markdown
### Phase 1: 寫出 PR 說明
```

### Bad Example
沒有照格式寫，標題也只有主題，看不出要完成什麼。

```markdown
## 第一階段：PR
```

## Rule 3: 步驟寫成 `- 1-1. 動詞 內容`，跳轉用步驟編號

- 強度：Must
- 編號前面的數字是 Phase、後面是步驟，動詞全大寫。
- 跳轉指到的步驟必須存在。

### Good Example
編號看得出 Phase 和步驟，動詞全大寫，跳轉指到存在的 2-1。

```markdown
### Phase 2: 寫出並檢查 PR 說明
- 2-1. WRITE 依改動寫出 PR 說明
- 2-2. READ 寫好的說明，對照改動檢查：有遺漏就回到 2-1，沒有遺漏就結束
```

### Bad Example
編號沒有 Phase，動詞是小寫，跳轉沒有用步驟編號。

```markdown
### Phase 2: 寫出並檢查 PR 說明
1. write 依改動寫出 PR 說明
2. read 寫好的說明，對照改動檢查：有遺漏就回到上一步，沒有遺漏就結束
```
