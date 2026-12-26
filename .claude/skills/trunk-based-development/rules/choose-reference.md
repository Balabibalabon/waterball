# 決定要讀哪些網站資料

「網站」是指 https://trunkbaseddevelopment.com ，資料都放在 `references/`。

## Rule 1: 依問題的主題對照下表，只讀需要的檔案

- 強度：Must
- 沒有用到的檔案不讀，免得重點被稀釋。

| 使用者在問 | 讀 |
|---|---|
| TBD 是什麼、距離、兩條鐵律、和 CI／CD 的關係 | `references/core-concepts.md` |
| 該不該用 TBD、用哪種風格、團隊多大、建置多慢算慢 | `references/choosing-a-style.md` |
| 每天怎麼 commit／push、短命分支規則、CI、快速建置、review | `references/daily-workflow.md` |
| 大改動、重構、換框架、未完成的功能、feature flag、多個 release 同時進行 | `references/large-changes.md` |
| release branch、hotfix、cherry-pick、tag、版本號、從 trunk 發布 | `references/releasing.md` |
| 做法對不對、和 GitFlow／GitHub flow 等模型比較 | `references/anti-patterns.md` |
| VCS 選擇、repo 太大、monorepo、sparse checkout | `references/scale-and-tooling.md` |
| 多個 AI agent、worktree、commit queue、AI review | `references/ai-agents.md` |
| 出處、歷史、案例數字、書單，或使用者質疑某個說法 | `references/sources.md` |

### Good Example
問題只和 repo 大小有關，讀一份就夠。

```markdown
使用者：我們的 monorepo 太大，有什麼辦法？
讀：`references/scale-and-tooling.md`
```

### Bad Example
release 和 AI agent 都和問題無關，多讀了兩份。

```markdown
使用者：我們的 monorepo 太大，有什麼辦法？
讀：`references/scale-and-tooling.md`、`references/releasing.md`、`references/ai-agents.md`
```

## Rule 2: 問題牽涉到好幾個主題時，每個主題的檔案都要讀

- 強度：Must
- 設計模式一定要讀 `references/choosing-a-style.md` 和 `references/daily-workflow.md`；從其他模型轉換時，再加上 `references/anti-patterns.md`。
- 健檢模式一定要讀 `references/anti-patterns.md`。

### Good Example
風格、日常流程、舊模型和發布都有讀到，建議才完整。

```markdown
使用者：我們想從 Mainline 換成 TBD，每個月 release 一次，該怎麼規劃？
讀：`references/choosing-a-style.md`、`references/daily-workflow.md`、`references/anti-patterns.md`、`references/releasing.md`
```

### Bad Example
只讀風格，回答就會漏掉 Mainline 的哪些習慣要停掉，以及每個月怎麼發布。

```markdown
使用者：我們想從 Mainline 換成 TBD，每個月 release 一次，該怎麼規劃？
讀：`references/choosing-a-style.md`
```
