# 核對出處

「網站」是指 https://trunkbaseddevelopment.com 。頁面路徑接在這個網址後面，例如 `/styles/`。

## Rule 1: 原文、數字和頁面路徑，要在 `references/` 的同一處找得到

- 強度：Must
- 回到讀過的檔案逐項核對：那一行有寫路徑就用那一行的；沒有寫，就用所在那一節標題的路徑。
- 不同頁面常常講同一件事，用字卻不同，所以不要憑印象填路徑。
- 找不到就不引用，或改標成一般實務。

### Good Example
這句原文寫在「觀察到的好習慣（`/observed-habits/`）」那一節，路徑一致。

```markdown
接近 release 時節奏不變：「Every day is the same」（來源：`/observed-habits/`）
```

### Bad Example
另一頁也談 code freeze，但沒有這句原文，使用者點過去會找不到。

```markdown
接近 release 時節奏不變：「Every day is the same」（來源：`/youre-doing-it-wrong/`）
```

## Rule 2: 依內容的強度選說法，不把舉例和預測說成規定

- 強度：Must
- 使用者可能會拿去跟團隊說「網站規定」，所以要分清楚。

| 內容 | 說法 |
|---|---|
| `references/` 標【規則】，或原文用 must、should not、do not | 網站規定 |
| 某個團隊的做法或案例 | 網站舉例 |
| 作者的主張，或標明是預測 | 網站認為、網站預測 |
| 網站沒有寫的建議 | 一般實務 |

### Good Example
Google 的數字是案例，所以說「網站舉例」。

```markdown
網站舉例，Google 平均每 30 秒就有一個 commit
```

### Bad Example
把案例說成規定，團隊會以為自己也要做到。

```markdown
網站規定每 30 秒要有一個 commit
```

## Rule 3: 網站沒有規定的事，先說明沒有規定，再給一般實務的建議

- 強度：Must
- 已知沒有規定的有：commit message 格式、release branch 的命名方式、一律用 squash、rebase 或 merge（網站說由團隊決定）、commit 大小的數字門檻。

### Good Example
使用者知道這是建議，可以自己決定要不要照做。

```markdown
網站沒有規定 release branch 怎麼命名。一般實務常用 `release/` 加版本號
```

### Bad Example
聽起來像網站的要求。

```markdown
依照 TBD，release branch 要命名成 `release/` 加版本號
```

## Rule 4: 人數、建置時間和同步秒數當作參考值，不當成硬門檻

- 強度：Should
- 網站自己也說，多大算小團隊還有爭議。
- 例外：`references/` 標【規則】的數字照規定寫，例如短命分支只能活一兩天。

### Good Example
說明是參考值，團隊可以依自己的情況調整。

```markdown
網站的參考值是 16 人以上改用短命分支，你們剛好 16 人，可以先看 review 跟不跟得上
```

### Bad Example
把參考值當成一定要遵守的界線。

```markdown
你們有 16 人，所以不能直接 commit 進 trunk
```
