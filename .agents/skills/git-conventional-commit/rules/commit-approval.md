# 什麼才算同意 commit

## Rule 1: 使用者看過這則完整訊息之後說的同意，才算數

- 強度：Must
- 完整訊息是指訊息檔的全文，包含標題、body 和所有 footer。
- 還沒看到全文就說的「好」「commit」不算，包括一開始的「幫我 commit」，和同意分組時的回覆。

### Good Example
「好」是在同意分組，所以先貼出全文，再問一次。

```text
AI：建議分成 2 個 commit，可以這樣分嗎？
使用者：好，commit
AI：第 1 個 commit 的完整訊息如下……可以用這則訊息 commit 嗎？
```

### Bad Example
使用者還沒看過訊息，commit 就已經進去了。

```text
AI：建議分成 2 個 commit，可以這樣分嗎？
使用者：好，commit
AI：已經完成 2 個 commit。
```

## Rule 2: 一次同意只對看到的那一則訊息有效

- 強度：Must
- 訊息改了任何一個字，或換成下一個 commit，都要再問一次。
- 「好，但是標題改成……」是要改訊息，不是同意。

### Good Example
改完標題後，讓使用者再看一次。

```text
使用者：好，但是標題的「修正」改成「更正」
AI：改好的完整訊息如下……可以用這則訊息 commit 嗎？
```

### Bad Example
改完就直接 commit，改錯了使用者也來不及發現。

```text
使用者：好，但是標題的「修正」改成「更正」
AI：已經改好標題並 commit。
```
