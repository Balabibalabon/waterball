# revert、squash merge 和改舊訊息

## Rule 1: revert 寫成 `revert:` 加上原本的標題，並附上被撤銷的 SHA

- 強度：Should
- `git revert` 預設的 `Revert "..."` 不是用 type 開頭，不符合規範，要改寫。
- 例外：專案歷史有自己的寫法時，照專案的，但 SHA 還是要附上。

### Good Example
看得出撤銷了哪一個 commit。

```text
revert: feat(booking): 新增預約功能

Refs: 676104e
```

### Bad Example
用了預設的訊息，工具認不出 type。

```text
Revert "feat(booking): 新增預約功能"
```

## Rule 2: squash merge 的訊息要涵蓋全部的 commit

- 強度：Must
- type 用最主要的改動決定。
- 只要其中一個 commit 有 breaking change，最後的訊息就要標示。

### Good Example
第 2 個 commit 的 breaking change 有帶到最後的訊息。

```text
合併的 commit：feat(api): 新增書籍封面、refactor(api)!: 刪掉 find_book()
訊息：
feat(api)!: 新增書籍封面

同時刪掉不再維護的 find_book()。

BREAKING CHANGE: find_book() 已刪除，請改用 get_book()
```

### Bad Example
只看第 1 個 commit，使用者不會知道 `find_book()` 不見了。

```text
合併的 commit：feat(api): 新增書籍封面、refactor(api)!: 刪掉 find_book()
訊息：
feat(api): 新增書籍封面
```

## Rule 3: 改舊訊息前，先說明會不會影響別人

- 強度：Must
- 詢問使用者能不能 commit 的時候，照下表一起說明影響。

| 舊 commit 的狀態 | 要說明什麼 | 使用者同意後執行 |
|---|---|---|
| 最新一個，還沒 push | 會改寫這個 commit | `git commit --amend --only -F 訊息檔` |
| 較早的，還沒 push | 它和之後的 commit 都會改寫 | `git rebase`，只改那一則訊息 |
| 已經 push，還沒發布 | 要 force push，會影響其他協作者 | 同上兩列；不自己 force push |
| 已經發布 | 建議不要改歷史，改在 CHANGELOG 補註 | 不執行 |

### Good Example
使用者知道後果之後才決定。

```text
這個 commit 已經 push，改訊息之後要 force push，其他人要重新同步。
可以用這則訊息改寫嗎？
```

### Bad Example
沒有提到已經 push，使用者同意之後才發現推不上去。

```text
可以用這則訊息改寫嗎？
```
