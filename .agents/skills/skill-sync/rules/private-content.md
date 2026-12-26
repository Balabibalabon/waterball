# 判斷疑似私人的內容能不能公開

## Rule 1: 真的金鑰和密碼一律不能上傳

- 強度：Must
- 私人的 repo 也一樣，因為之後可能改成公開，也可能分享給別人。
- 一看就知道要自己替換的假值不算，例如 `YOUR_TOKEN`、`xxxx`。

### Good Example
真的金鑰擋下來，假值放行。

```text
fetch.py 第 3 行：像是真的 GitHub 金鑰 → 不能上傳
README.md 第 8 行：TOKEN="YOUR_TOKEN" → 可以公開
```

### Bad Example
repo 改成公開之後，金鑰就外流了。

```text
fetch.py 第 3 行：像是真的 GitHub 金鑰 → repo 是私人的，可以上傳
```

## Rule 2: 看得出是使用者本人的資料，沒有使用者同意不能公開

- 強度：Must
- 包含真的 email、電話、公司內部網址，以及寫著真實帳號的電腦路徑。
- 真實帳號的路徑在其他電腦也找不到檔案，建議改成相對路徑。
- 拿來示範的內容可以公開，例如 `/home/username`、`name@example.com`，不要為了它停下來。

### Good Example
分得出哪個是本人的路徑，哪個只是示範。

```text
SKILL.md 第 12 行：/home/lin/notes → 沒過，lin 是這台電腦的帳號
rules/path.md 第 5 行：/home/username/notes → 可以公開，只是示範
```

### Bad Example
只看格式就擋，使用者每次都要解釋示範用的路徑。

```text
SKILL.md 第 12 行：/home/lin/notes → 沒過
rules/path.md 第 5 行：/home/username/notes → 沒過
```

## Rule 3: 分不出是真的還是示範，就當成沒過並詢問使用者

- 強度：Must
- 上傳之後就算刪掉，也可能已經被別人看到。

### Good Example
分不出來，所以先問。

```text
config.md 第 4 行：password = "sunny-day-42" → 沒過，看不出是真的還是示範，詢問使用者
```

### Bad Example
自己猜它是示範，猜錯就收不回來。

```text
config.md 第 4 行：password = "sunny-day-42" → 可以公開，看起來像隨便打的
```
