# commit message 的寫法

## Rule 1: 格式只照 Conventional Commits 1.0.0 和專案自己的設定

- 強度：Must
- 第一行是 `type(scope)!: description`，scope 和 `!` 選填；`!` 緊接在冒號前，冒號後面空一格。
- body 和 footer 選填，前面各空一行。footer 寫成 `Token: 內容` 或 `Token #內容`，Token 裡的空格改用 `-`，只有 `BREAKING CHANGE` 例外，而且要全大寫。
- 規範沒有規定的事不要求使用者改，例如字數上限、結尾的句點、要用祈使句；專案的 commit 設定有規定才照做。
- 規範原文：https://www.conventionalcommits.org/en/v1.0.0/#specification

### Good Example
`!` 在冒號前，各段之間有空行，Token 用 `-` 連接。

```text
feat(api)!: 查詢書籍改用 ISBN

書名會重複，用書名查常常找到別本書。

BREAKING CHANGE: find_book() 的參數從書名改成 ISBN
Reviewed-by: Lin
```

### Bad Example
`!` 放錯位置、冒號後面沒有空格、各段沒有空行，工具讀不出這是 breaking change。

```text
feat!(api):查詢書籍改用 ISBN
書名會重複，用書名查常常找到別本書。
breaking change: find_book() 的參數從書名改成 ISBN
Reviewed by: Lin
```

## Rule 2: description 和 body 用專案歷史的主要語言

- 強度：Must
- 專案沒有歷史時，用使用者對話的語言。
- type、scope、`BREAKING CHANGE` 和 footer 的 Token 不翻譯，工具靠它們辨認。

### Good Example
歷史是英文，使用者用中文對話，訊息還是寫英文。

```text
歷史：feat(loan): add renewal
使用者：幫我 commit
訊息：fix(loan): count the due date as overdue
```

### Bad Example
跟著對話改用中文，同一個專案的歷史就混了兩種語言。

```text
歷史：feat(loan): add renewal
使用者：幫我 commit
訊息：fix(loan): 到期當天也算逾期
```

## Rule 3: description 寫出具體改了什麼

- 強度：Must
- 只看這一行，就知道這個 commit 做了什麼。

### Good Example
知道修的是哪個 bug。

```text
fix(loan): 修正逾期天數少算一天
```

### Bad Example
格式正確，但看不出修了什麼。

```text
fix(loan): 修 bug
```

## Rule 4: body 寫為什麼改

- 強度：Should
- 改了什麼從 diff 就看得到，原因和原本的行為才需要寫。
- 例外：只看 description 就知道原因時，可以不寫 body。
- 從 diff 和對話看不出原因時，不要自己編，只寫看得到的行為差異。

### Good Example
看得出原本哪裡不對。

```text
fix(loan): 修正逾期天數少算一天

原本從到期日的隔天才開始算，和借書規則寫的不一樣。
```

### Bad Example
只是把 diff 重講一次。

```text
fix(loan): 修正逾期天數少算一天

把 overdue_days() 裡的 - 1 刪掉。
```

## Rule 5: breaking change 同時用 `!` 和 `BREAKING CHANGE` footer

- 強度：Should
- `!` 讓人在歷史裡一眼看到，footer 寫清楚什麼壞了、使用者要怎麼改。
- 例外：description 已經講清楚時，可以只用 `!`。

### Good Example
使用者知道要把書名換成 ISBN。

```text
feat(api)!: 查詢書籍改用 ISBN

BREAKING CHANGE: find_book() 不再接受書名，請改傳 ISBN，
可以先用 search_titles() 從書名查到 ISBN。
```

### Bad Example
知道有東西壞了，但不知道要怎麼改。

```text
feat(api)!: 改變查詢方式
```

## Rule 6: 署名和其他 footer 在給使用者看之前就放好，而且不能捏造

- 強度：Must
- 使用者、專案或執行環境要求加的署名（例如 `Co-Authored-By`、`Signed-off-by`），寫訊息時就放進去，使用者才會看到真正要 commit 的內容。
- issue 編號、reviewer 和共同作者，只寫有人明確提供的。

### Good Example
執行環境要求加署名，第一次寫進訊息檔時就有。

```text
fix(loan): 修正逾期天數少算一天

Co-Authored-By: Claude <noreply@anthropic.com>
```

### Bad Example
訊息檔裡沒有署名，打算 commit 時才補；issue 編號也沒有人提供過。

```text
fix(loan): 修正逾期天數少算一天

Refs: #42
```
