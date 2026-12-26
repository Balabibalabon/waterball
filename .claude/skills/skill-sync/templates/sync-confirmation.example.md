# 上傳前確認：fridge-chef、shopping-list

目標 repo：https://github.com/lin/my-skills
分支：main

如果這個 repo 是公開的，所有人都看得到上傳的內容。

## 檢查結果

- 格式、提到的檔案、搭配的 skill：通過
- 私人內容：找到 1 個電腦路徑 `/home/username/menu`，只是示範，可以公開

## 會上傳的檔案

每個檔案都會放進 `.claude/skills/` 和 `.agents/skills/`，兩邊內容相同。

| 檔案 | 變更 |
|---|---|
| fridge-chef/SKILL.md | 修改 |
| fridge-chef/rules/leftover.md | 刪除 |
| shopping-list/SKILL.md | 新增 |

## 會一起上傳的舊 commit

- a1b2c3d docs: 更新今年的菜單
- d4e5f6a fix: 修正錯字

## 會受影響的其他內容

- `menu.md` 會移出 staged，檔案內容不變
- `.agents/skills/fridge-chef/SKILL.md` 還沒 commit 的修改會被蓋掉

可以上傳到 https://github.com/lin/my-skills 嗎？同意後，會再請你確認 commit 訊息。
