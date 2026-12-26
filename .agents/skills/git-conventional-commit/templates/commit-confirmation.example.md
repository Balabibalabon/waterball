完整的 commit 訊息：

```text
feat(api)!: 查詢書籍改用 ISBN

書名會重複，用書名查常常找到別本書。

BREAKING CHANGE: find_book() 不再接受書名，請改傳 ISBN。
Co-Authored-By: Claude <noreply@anthropic.com>
```

會 commit 的檔案：

- `library/api.py`
- `tests/test_api.py`

為什麼用 `feat(api)`：使用者多了用 ISBN 查書的方法，改動都在 API。

Breaking change：有，原本用書名呼叫 `find_book()` 的程式都要修改。

可以用這則訊息 commit 嗎？
