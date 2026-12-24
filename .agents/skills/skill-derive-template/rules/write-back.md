# 樣板怎麼接回那一步

## Rule 1: 骨架和範例的路徑都寫進那一步，並寫明怎麼用

- 強度：Must
- 骨架用來照著填，範例用來看填好的樣子；少寫一個，AI 就只能自己猜。
- 路徑從 skill 資料夾開始寫，用實際的檔名。

### Good Example
兩個檔案都有寫，也看得出骨架要照著填、範例只是參考。

```markdown
改寫前：
- 1-3. WRITE 寫出課程公告給使用者

改寫後：
- 1-3. WRITE 照 `templates/course-notice.md` 的骨架填寫，參考 `templates/course-notice.example.md`，寫出課程公告給使用者
```

### Bad Example
沒有寫範例的路徑，AI 不知道有填好的樣子可以參考。

```markdown
改寫前：
- 1-3. WRITE 寫出課程公告給使用者

改寫後：
- 1-3. WRITE 照 `templates/course-notice.md` 的骨架填寫，寫出課程公告給使用者
```

## Rule 2: 改寫後，編號、動詞和產出都跟原本一樣

- 強度：Must
- 產出是這一步做完會得到的東西，後面的步驟要靠它繼續做。
- 只改要展開的那一步，其他步驟一個字都不動，別的步驟才跳得回來。

### Good Example
只多了兩個檔案的用法，做完一樣會把課程公告給使用者。

```markdown
改寫前：
- 1-3. WRITE 寫出課程公告給使用者

改寫後：
- 1-3. WRITE 照 `templates/course-notice.md` 的骨架填寫，參考 `templates/course-notice.example.md`，寫出課程公告給使用者
```

### Bad Example
動詞換成 READ，也沒有寫出課程公告，後面的步驟拿不到東西。

```markdown
改寫前：
- 1-3. WRITE 寫出課程公告給使用者

改寫後：
- 1-3. READ `templates/course-notice.md` 的骨架和 `templates/course-notice.example.md` 的範例，套用格式
```

## Rule 3: 格式只寫在樣板，其他地方原本寫的要刪掉

- 強度：Must
- 步驟和規則檔裡原本寫的格式，搬進樣板後都要刪掉，以後要改只改一個地方。
- 刪掉的只有格式，判斷標準和限制要留在原本的地方。

### Good Example
「標題、時間、地點各一行」已經在樣板裡，步驟就刪掉；「不超過一頁」是限制，留在步驟裡。

```markdown
改寫前：
- 1-3. WRITE 寫出課程公告給使用者，標題、時間、地點各一行，不超過一頁

改寫後：
- 1-3. WRITE 照 `templates/course-notice.md` 的骨架填寫，參考 `templates/course-notice.example.md`，寫出課程公告給使用者，不超過一頁
```

### Bad Example
樣板和步驟都寫了「標題、時間、地點各一行」，只改其中一邊，兩邊就會對不起來。

```markdown
改寫前：
- 1-3. WRITE 寫出課程公告給使用者，標題、時間、地點各一行，不超過一頁

改寫後：
- 1-3. WRITE 照 `templates/course-notice.md` 的骨架填寫，參考 `templates/course-notice.example.md`，寫出課程公告給使用者，標題、時間、地點各一行，不超過一頁
```
