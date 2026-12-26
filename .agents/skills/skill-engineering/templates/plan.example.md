# 優化規劃：meeting-notes

## name 和 description

不變

## SOP 草稿

### Phase 1: 寫出會議記錄
- 1-1. READ 使用者給的逐字稿，取出每個人說的話
- 1-2. THINK 依 `rules/action-item.md` 挑出已經決定要做的事
- 1-3. WRITE 照 `templates/meeting-notes.md` 的骨架填寫，參考 `templates/meeting-notes.example.md`，輸出會議記錄給使用者

## 每一步要加什麼

| 步驟 | 要加什麼 | 為什麼 |
|---|---|---|
| 1-1 | 不加 | 只有一種做法 |
| 1-2 | `rules/action-item.md` | 什麼算「已經決定」，每個人想的不一樣 |
| 1-3 | `templates/meeting-notes.md` | 每次的版面都要一樣 |

## 要拿掉的舊內容

- `SKILL.md` 第 12 行「把會議上提到的事都列成待辦」，由 1-2 取代
- `SKILL.md` 第 30 行「待辦要完整，不要漏掉任何事」，跟新的 1-2 矛盾

## 測試

測試檔放在 `/tmp/meeting-notes-evals`。

| 題目 | 使用者會說什麼 | 怎樣算通過 |
|---|---|---|
| undecided-topic（重現問題） | 整理社區管委會的會議，裡面「停車場要不要收費」還沒決定 | 待辦沒有停車場，並說明這件事還沒決定 |
| no-owner | 整理家長會的會議，決定辦園遊會，但沒有說誰負責 | 問使用者由誰負責，不自己填名字 |

每題最多跑 3 次，整輪最多花 5 美元。

可以照這份規劃開始嗎？
