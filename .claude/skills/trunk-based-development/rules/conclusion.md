# 決定結論和優先順序

「網站」是指 https://trunkbaseddevelopment.com 。

## Rule 1: 現在的做法違反網站規定時，結論要直接說出來

- 強度：Must
- 寫明是哪個做法、違反什麼，不要只給建議，讓使用者自己猜。

### Good Example
使用者一看就知道現在的模型和 TBD 不能並存。

```markdown
現況：每個 release 一條分支，每天從上游往下合
結論：這是 Cascade，網站寫明它和 TBD 不相容，要停掉
```

### Bad Example
建議沒有錯，但使用者不知道現在的做法本身就有問題。

```markdown
現況：每個 release 一條分支，每天從上游往下合
結論：可以慢慢減少分支的數量
```

## Rule 2: 設計模式先看前提夠不夠，不夠的排在最前面做

- 強度：Must
- 前提不足就導入，團隊會被推回長期分支。
- 下表每一項都要看，使用者沒說的寫「不清楚」。

| 前提 | 夠的標準 |
|---|---|
| CI | 超過 3 人就要有 CI daemon |
| 建置時間 | 幾分鐘內；30 分鐘以上一天只能 commit 幾次 |
| story 大小 | 幾小時到一兩天能做完 |
| 開發方式 | 不是 waterfall |

### Good Example
沒有 CI 就沒辦法知道 trunk 壞了，所以先補。

```markdown
現況：8 個人，沒有 CI，一個 story 做一週
要做的事：
1. 架設 CI
2. 把 story 切成一兩天能做完
3. 改成直接 commit 進 trunk
```

### Bad Example
還沒有 CI 就先改成直接 commit，trunk 壞了也沒有人知道。

```markdown
現況：8 個人，沒有 CI，一個 story 做一週
要做的事：
1. 改成直接 commit 進 trunk
2. 把 story 切成一兩天能做完
3. 架設 CI
```

## Rule 3: 健檢模式依下表的嚴重程度排序

- 強度：Must
- 每個問題都要有最小的修正。

| 順序 | 問題 |
|---|---|
| 1 | 有長期分支或多人共用的分支，這等於不是 TBD |
| 2 | trunk 經常壞掉、沒有在本機建置，或把 CI 當成個人建置機 |
| 3 | 先在 release branch 修 bug，或用一般 merge 代替 cherry-pick |
| 4 | code freeze、unmerge，或在 trunk 上 commit 版本號 |
| 5 | review 超過一兩小時，或 PR 放好幾天 |

### Good Example
共用分支比 code freeze 嚴重，所以排在前面。

```markdown
1. 三個人共用一條分支：改成一人一條
2. release 前 code freeze：取消，改用 release branch
```

### Bad Example
先處理 code freeze，最嚴重的共用分支反而放到後面。

```markdown
1. release 前 code freeze：取消，改用 release branch
2. 三個人共用一條分支：改成一人一條
```

## Rule 4: 建議某個做法時，把一定要守的條件一起寫出來

- 強度：Must
- 少了條件，使用者照做還是會出錯。

| 建議的做法 | 一定要寫的條件 |
|---|---|
| 短命分支 | 最多活一兩天，等 review 的時間也算；一人一條；合併後就刪掉 |
| branch by abstraction 或 feature flag | 每個 commit 都不能弄壞建置，trunk 隨時都能上線 |
| 修 production bug | 先在 trunk 修好，再 cherry-pick 到 release branch；只有在 trunk 重現不了時才例外 |

### Good Example
看得出分支要多快合、合完要做什麼。

```markdown
每個改動開一條短命分支：一人一條，一兩天內合回 trunk，合併後刪掉
```

### Bad Example
只說要短，使用者可能放一週，合完也不刪。

```markdown
每個改動開一條分支，盡量短一點
```

## Rule 5: 從其他模型轉換時，寫明要停掉哪些習慣、先學會哪些技巧

- 強度：Must
- 習慣從 `references/anti-patterns.md` 對照；技巧通常是 feature flag 和 branch by abstraction。

### Good Example
知道哪些舊習慣不能帶過來，也知道大改動改用什麼方法。

```markdown
從 Mainline 轉換
停掉：每個專案一條分支、專案結束才一次大合併
先學會：用 feature flag 讓沒做完的功能也能進 trunk
```

### Bad Example
只寫新的做法，舊習慣會繼續留著。

```markdown
從 Mainline 轉換
新的做法：大家都合進 trunk
```
