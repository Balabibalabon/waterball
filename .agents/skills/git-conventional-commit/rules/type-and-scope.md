# 決定 type、scope 和 breaking change

## Rule 1: type 依改動的性質選，不依改了哪個檔案選

- 強度：Must
- 從下表選；專案歷史有慣用的 type 就用專案的。
- 沒有其他依據時，type 用小寫。

| type | 什麼時候用 | 影響的版本 |
|---|---|---|
| `feat` | 使用者多了以前做不到的事 | MINOR |
| `fix` | 修正不符合預期的行為 | PATCH |
| `docs` | 只改文件 | 無 |
| `style` | 只改空白、排版等程式碼格式；改畫面外觀不算 | 無 |
| `refactor` | 不修 bug、不加功能的程式碼改動 | 無 |
| `perf` | 提升效能 | 無 |
| `test` | 只新增或修正測試 | 無 |
| `build` | 建置方式或依賴套件 | 無 |
| `ci` | CI 的設定和腳本 | 無 |
| `chore` | 不動到程式碼和測試的雜項 | 無 |
| `revert` | 撤銷之前的 commit | 無 |

### Good Example
改的是設定檔，但使用者因此能多借一本書，所以是新功能。

```text
改動：config.yaml 的借書上限從 5 本改成 6 本
type：feat
```

### Bad Example
只看到改的是設定檔就選 `chore`，版本號不會跳，使用者也不會知道能多借一本。

```text
改動：config.yaml 的借書上限從 5 本改成 6 本
type：chore
```

## Rule 2: 容易混淆的情況照下表選

- 強度：Should
- 例外：專案歷史對同一種情況有固定的選法時，照專案的。

| 情況 | type |
|---|---|
| 改善既有功能，原本沒有錯 | `feat` |
| 補上缺少的錯誤處理，避免當機 | `fix` |
| 升級依賴套件，為了修安全漏洞或 bug | `fix` |
| 單純升級依賴套件的版本 | `build` |
| 修正文件裡寫錯的範例程式碼 | `docs` |
| 修正測試本身的錯誤 | `test` |
| 重構時修了 bug，而且 bug 是重點 | `fix` |

### Good Example
原本的搜尋沒有錯，只是變得更好用，所以用 `feat`。

```text
改動：搜尋書名時，不分大小寫也找得到
原本：文件寫明要分大小寫
type：feat
```

### Bad Example
原本就照文件運作，不是 bug，用 `fix` 會讓版本號跳錯一級。

```text
改動：搜尋書名時，不分大小寫也找得到
原本：文件寫明要分大小寫
type：fix
```

## Rule 3: 會讓既有使用者升級後壞掉的改動，一定要標成 breaking change

- 強度：Must
- 包括：刪除或改名公開的 API、改變參數或回傳格式、改變設定檔格式、提高最低支援版本、改變預設行為。
- 任何 type 都可能是 breaking change；還在 0.y.z 的專案也一樣要標。

### Good Example
重構時刪掉了別人在用的函式，照樣標出來。

```text
改動：整理程式時刪掉公開的 find_book()
判斷：refactor，是 breaking change
```

### Bad Example
覺得重構不會影響使用者，結果升級後呼叫 `find_book()` 的程式都壞了。

```text
改動：整理程式時刪掉公開的 find_book()
判斷：refactor，不是 breaking change
```

## Rule 4: scope 用專案既有的名詞，說不出單一範圍就省略

- 強度：Must
- 從專案歷史找名稱，不自創意思相同的新名稱；沒有既有名稱時，用模組或目錄的名稱。

### Good Example
歷史已經用 `loan`，就繼續用。

```text
歷史：feat(loan): 新增借書功能
這次：fix(loan): 修正逾期天數少算一天
```

### Bad Example
`borrow` 和 `loan` 是同一件事，之後用 scope 找紀錄會漏掉一半。

```text
歷史：feat(loan): 新增借書功能
這次：fix(borrow): 修正逾期天數少算一天
```
