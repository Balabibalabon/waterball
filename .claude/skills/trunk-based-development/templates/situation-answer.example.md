不要等整條分支都做完才合。今天先把它拆小，分批合回 trunk。這條分支開了九天，已經超過網站規定的一兩天。

來源路徑都接在 `https://trunkbaseddevelopment.com` 後面。

## 為什麼

- 分支超過兩天，就有變成長期分支的風險。（來源：`/short-lived-feature-branches/`）
- 越晚合併，和整合好的產品差得越多，衝突也越難解。（來源：`/5-min-overview/`）

## 現在要做的步驟

1. 把 trunk 合進你的分支，解完衝突後，在本機跑一次完整建置。（來源：`/short-lived-feature-branches/`）
2. 把改動拆成幾個小 PR，重構先合，功能後合，每一個都要能單獨上線。（來源：`/short-lived-feature-branches/`）
3. 還沒做完的部分用 feature flag 關著再合，每個 commit 都不能弄壞建置，trunk 隨時都能上線。（來源：`/feature-flags/`、`/5-min-overview/`）
4. 合併後刪掉分支。（來源：`/short-lived-feature-branches/`）

## 以後怎麼避免

- 把 story 切到幾小時內就能送 review，最多不超過一兩天。（來源：`/deciding-factors/`）
- 在看板上標出開超過兩天的分支，每天站立會議先處理。（一般實務）

## 還需要確認的事

- 明天要驗收的是整個登入功能，還是其中一部分？
