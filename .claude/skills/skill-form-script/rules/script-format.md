# 腳本檔的格式規範

## Rule 1: 一支腳本只做一件事，檔名寫出這件事

- 強度：Must
- 一件事是指輸出只回答一個問題，例如「每個段落有幾個字」；要回答兩個問題就拆成兩支，才能單獨執行、單獨檢查。
- 檔名用英文動詞開頭，單字之間用底線，例如 `count_words.py`，放在 `scripts/`。
- 拆開或改名後，不要自己改 SOP，列出還在用舊檔名的步驟告訴使用者。

### Good Example
兩件事分成兩支，看檔名就知道各做什麼。

```text
scripts/count_words.py：算出每個段落的字數
scripts/find_dead_links.py：找出打不開的連結
```

### Bad Example
一支做兩件事，只想算字數時也得等它檢查完所有連結，檔名也看不出用途。

```text
scripts/check.py：算出每個段落的字數，再找出打不開的連結
```

## Rule 2: 開頭寫明 Python 版本和需要的套件，沒用到套件也要寫

- 強度：Must
- 寫在檔案最前面的 `# /// script` 到 `# ///` 之間，`uv run` 會照著準備好套件。
- 沒用到套件就寫 `dependencies = []`，這樣 `uv run` 也不會去安裝目前專案的套件。
- 標準函式庫做得到就不加套件，沒有 uv 的人才能直接用 `python3` 執行。

### Good Example
`uv run` 看得懂這個區塊，會自動裝好 markdown-it-py。

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown-it-py>=3"]
# ///

from markdown_it import MarkdownIt
```

### Bad Example
只用一般註解提醒，要等執行失敗才會發現缺套件。

```python
# 執行前請先安裝 markdown-it-py

from markdown_it import MarkdownIt
```

## Rule 3: 說明寫清楚用途、執行方式、輸入和輸出

- 強度：Must
- 寫在檔案開頭的 docstring，只看說明就知道怎麼用，不必讀完整份程式碼。

### Good Example
四件事都寫了，AI 知道要給什麼、會得到什麼。

```python
"""算出 Markdown 檔每個段落的字數。

執行：uv run count_words.py 文章.md
輸入：一個 Markdown 檔的路徑
輸出：每行一個段落，格式是「標題｜字數」
"""
```

### Bad Example
只有名稱，不知道要給什麼參數，也不知道會印出什麼。

```python
"""字數工具"""
```

## Rule 4: 失敗時說明原因，並回傳非 0 的結束代碼

- 強度：Must
- 結束代碼不是 0，AI 才知道執行失敗。
- 檔案不存在、格式不對這類想得到的錯誤，要寫出哪裡錯、怎麼修，不要只丟出 traceback。

### Good Example
`sys.exit` 收到文字時會印出訊息並回傳 1，AI 知道失敗了，也知道怎麼修。

```python
if not path.exists():
    sys.exit(f"找不到 {path}，請確認路徑是不是 Markdown 檔")
```

### Bad Example
回傳 0，AI 會以為執行成功，只是文章裡沒有段落。

```python
if not path.exists():
    print("沒有結果")
    sys.exit(0)
```

## Rule 5: 輸出可能很長時設上限，並寫明省略了多少

- 強度：Must
- 上限有預設值，也能用參數調整；先排序再截斷，讓最重要的先出現。
- 第一行寫總共找到幾個、列出幾個，AI 才知道清單完不完整。

### Good Example
AI 看得出還有 100 個沒列出來，需要時可以把上限調高。

```text
找到 120 個段落，列出字數最多的 20 個，省略 100 個
- 安裝說明｜1830
- 常見問題｜1422
```

### Bad Example
只列出前面 20 個，卻沒有說明，AI 會以為這就是全部。

```text
- 安裝說明｜1830
- 常見問題｜1422
```

## Rule 6: 用最簡單、夠用的寫法

- 強度：Should
- 一支腳本以 80 行以內為目標，人才看得懂、改得動。
- 只做收到的要求，只處理常見的情況；少見的情況不處理，在說明裡寫明限制。
- 例外：不處理就會給出錯誤的結果時，可以超過 80 行。

### Good Example
只處理會遇到的情況，不處理的寫在說明裡，短到可以整份讀完。

```text
要求：列出資料夾裡每個檔案的大小
處理：一般檔案、子資料夾
說明裡寫明的限制：捷徑會略過
長度：35 行
```

### Bad Example
為了很少遇到的情況多寫了一百多行，還加了沒人要求的 JSON 輸出。

```text
要求：列出資料夾裡每個檔案的大小
處理：一般檔案、子資料夾、捷徑、互相指向的捷徑、壓縮檔裡的檔案，還能輸出 JSON
長度：180 行
```
