# 測試題目和評分標準

## Rule 1: 題目、評分標準和執行方式都寫成檔案，用腳本執行

- 強度：Must
- 只用 `scripts/run_evals.py` 執行，模型、執行次數和評分的 prompt 都寫死在裡面，每次測的條件才會一樣。
- 不自己另外下指令測，也不憑印象說通過。

### Good Example
每次都用同樣的題目、標準和執行方式，新舊版本才能比較。

```text
題目：evals/undecided-topic/prompt.md
評分標準：evals/undecided-topic/graders/01-not-listed.md
執行：uv run scripts/run_evals.py meeting-notes evals
```

### Bad Example
每次問法都不一樣，結果沒辦法比較。

```text
題目：在對話裡請另一個 AI「看看 meeting-notes 有沒有變好」
評分標準：看完覺得不錯就算通過
執行：臨時下指令
```

## Rule 2: 題目不能跟 skill 的範例一樣

- 強度：Must
- 題目和規則、樣板裡的範例相同時，AI 照抄範例就會通過，測不出它是不是真的會做。

### Good Example
換成不同的會議，AI 要自己判斷。

```text
skill 裡的範例：供應商會議，「要不要換供應商」還沒決定
題目：社區管委會的會議，「停車場要不要收費」還沒決定
```

### Bad Example
題目就是範例，照抄也會通過。

```text
skill 裡的範例：供應商會議，「要不要換供應商」還沒決定
題目：供應商會議，「要不要換供應商」還沒決定
```

## Rule 3: 程式判斷得了的標準就用程式判斷，需要看懂意思的才交給 AI 評分

- 強度：Must
- 程式每次判斷的結果都一樣，也不花額度。
- 一個檔案只放一條標準，寫看得到的結果，沒過時才知道是哪裡錯。

### Good Example
有沒有列出來用文字比對，理由對不對才交給 AI。

```text
01-not-listed.md（regex）：待辦裡沒有「停車場」
02-says-undecided.md（llm）：有說明停車場收費還沒決定
```

### Bad Example
文字比對就能判斷的也交給 AI，兩件事又擠在一條，沒過時不知道是哪一件。

```text
01-quality.md（llm）：待辦列得正確，沒有停車場，也有說明還沒決定
```

## Rule 4: 優化時，重現問題的那一題要舊版本沒過、新版本通過

- 強度：Must
- 舊版本也通過，代表這一題抓不到使用者遇到的問題，要換題目或重新找根因。

### Good Example
看得出問題原本存在，改完之後不見了。

```text
undecided-topic｜舊版本沒過，把停車場收費列成待辦｜新版本通過
```

### Bad Example
舊版本本來就會過，證明不了問題已經解決。

```text
undecided-topic｜舊版本通過｜新版本通過
```

## Rule 5: 從最少的題目開始，每一題抓一種不同的錯

- 強度：Should
- 先出 2 到 4 題；每多一題，一輪最多就多 3 個 AI 對話。
- 例外：使用者要求多測時，照使用者的決定。

### Good Example
兩題各抓一種錯。

```text
undecided-topic：還沒決定的事不能列成待辦
no-owner：決定了但沒有人負責，要問使用者
```

### Bad Example
三題抓的是同一種錯，只是多花額度。

```text
undecided-parking：停車場收費還沒決定，不能列成待辦
undecided-paint：外牆顏色還沒決定，不能列成待辦
undecided-gym：健身房還沒決定，不能列成待辦
```
