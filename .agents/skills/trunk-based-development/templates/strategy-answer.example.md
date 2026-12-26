建議改成短命 feature branch，加上一條 trunk。你們現在每個專案各開一條長期分支，這是 Mainline，網站寫明它和 trunk-based development 正好相反，要停掉。

來源路徑都接在 `https://trunkbaseddevelopment.com` 後面。

## 建議的風格

短命 feature branch：你們有 35 個人，超過網站的參考值 15 人，用 PR 會比直接 commit 進 trunk 順。（來源：`/short-lived-feature-branches/`）

## 前提是否足夠

| 前提 | 現況 | 夠不夠 | 不夠會怎樣 |
|---|---|---|---|
| CI | 每個 commit 都會跑 | 夠 | 無 |
| 本機建置時間 | 12 分鐘 | 偏慢，先改善 | 每個人一天能 commit 的次數變少，大家會把改動累積在分支上 |
| story 大小 | 大約一週 | 太大，要切小 | 分支會開超過兩天，變成長期分支 |
| 不是 waterfall | 不清楚 | 待確認 | waterfall 和 trunk-based development 不相容，要先改變開發方式 |

## 要做的事

依優先順序：

### 階段一：先補前提，分支照舊

1. **把建置縮短到幾分鐘**：push 前只跑編譯和快速的測試，完整測試交給 CI。取代：每次都跑完 12 分鐘的建置。（來源：`/fast-green-builds/`）
2. **用 feature flag 讓沒做完的功能也能進 trunk**：每個 commit 都不能弄壞建置，trunk 隨時都能上線。取代：功能做完才合併。（來源：`/feature-flags/`、`/5-min-overview/`）

### 階段二：一個小組試行一個月，再換全部的人

3. **每個改動開一條短命分支**：一人一條，連等 review 的時間在內，一兩天就合回 trunk，合併後刪掉。取代：每個專案一條長期分支，專案結束才一次大合併。（來源：`/short-lived-feature-branches/`）
4. **發布前幾天才從 trunk 切 release branch**：bug 先在 trunk 修好，再 cherry-pick 過去；只有在 trunk 重現不了時才例外。取代：從專案分支直接發布。（來源：`/branch-for-release/`）

## 另外要停掉的做法

- release 前的 code freeze：接近發布時，工作節奏不該改變。（來源：`/observed-habits/`）
- 每次發布後在 trunk 上 commit 新的版本號：容易造成衝突，版本號改從 tag 取得。（來源：`/youre-doing-it-wrong/`）

## 還需要確認的事

- 正式環境要同時維護幾個版本？這會影響 release branch 要留多久。
- 有沒有規定每個改動都要有指定的人審核？
