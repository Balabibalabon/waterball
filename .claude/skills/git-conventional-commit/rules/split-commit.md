# 要不要拆成多個 commit

## Rule 1: 改動符合好幾個 type 時，一個 type 拆成一個 commit

- 強度：Should
- 例如同時修了 bug、加了功能、改了文件，就拆成 `fix`、`feat`、`docs`。
- 例外：拆開後，中間的 commit 會讓程式壞掉就不拆。這時選影響最大的 type，順序是 breaking change、`feat`、`fix`、其他，並在 body 說明附帶的改動。

### Good Example
修 bug 和加功能分開，之後要撤銷其中一個也不會影響另一個。

```text
staged：修正逾期天數少算一天、新增預約功能
第 1 組：fix(loan): 修正逾期天數少算一天
第 2 組：feat(booking): 新增預約功能
```

### Bad Example
兩件事放在同一個 commit，看標題不會知道裡面還修了 bug。

```text
staged：修正逾期天數少算一天、新增預約功能
只有 1 組：feat(booking): 新增預約功能
```

## Rule 2: 同一個檔案裡有兩組的改動時，依改動分，不依檔案分

- 強度：Must
- 列出分組時寫明每一組包含檔案的哪一段；放進 staged 時用 `git add -p` 或 `git apply --cached`，只放那一段。

### Good Example
同一個檔案寫明各放哪一段。

```text
第 1 組：loan.py 的 overdue_days()
第 2 組：loan.py 的 renew()
```

### Bad Example
整個檔案都放進第 1 組，續借功能也跟著進了 `fix`。

```text
第 1 組：loan.py
第 2 組：沒有檔案了
```
