---
name: git-conventional-commit
description: 當要 commit、寫或改 commit message、拆分 commit、不確定該用哪個 type、要標示 breaking change，或檢查訊息格式時使用，沒有提到 Conventional Commits 也適用。負責判斷 type、scope 和 breaking change，寫出符合 Conventional Commits 1.0.0 的訊息並完成 commit。不負責分支策略和合併方式，那交給 trunk-based-development。
---

## SOP

### Phase 1: 看懂這次的變更
- 1-1. THINK 依使用者的要求判斷要做什麼：要 commit、寫訊息、拆 commit 或改舊訊息就到 1-2；只問寫法或檢查一則訊息就到 4-1
- 1-2. READ 最近 15 筆 commit 和專案的 commit 設定（commitlint、`.czrc`、`CONTRIBUTING.md`），找出慣用的語言、type、scope 和要遵守的設定
- 1-3. READ staged 的變更，改舊訊息時改讀那個 commit，弄清楚改了什麼、為什麼改：有內容就到 2-1；沒有 staged 的變更就到 1-4
- 1-4. WRITE 列出還沒 staged 的檔案，詢問使用者要放進哪些
- 1-5. READ 使用者的回覆，收到前停在這一步：指定了檔案就到 1-6；不做了就結束；沒有明確指定就回答問題，繼續停在這一步
- 1-6. DELEGATE 執行 `git add`，只加入使用者指定的檔案，回到 1-3

### Phase 2: 決定怎麼分 commit
- 2-1. THINK 依 `rules/split-commit.md` 判斷要不要拆：不用拆就到 3-1；要拆就到 2-2
- 2-2. WRITE 列出每一組的檔案和預計的標題，詢問使用者能不能這樣分
- 2-3. READ 使用者的回覆，收到前停在這一步：同意分組就到 2-4；要調整就回到 2-1；不拆就到 3-1；不做了就結束；沒有明確同意就回答問題，繼續停在這一步
- 2-4. DELEGATE 執行 `git reset` 和 `git add`，只把下一組放進 staged

### Phase 3: 寫訊息，取得同意後 commit
- 3-1. THINK 依 `rules/type-and-scope.md` 決定 type、scope 和是不是 breaking change；revert、squash merge 和改舊訊息時，同時依 `rules/special-commits.md`
- 3-2. WRITE 依 `rules/commit-message.md` 把完整訊息寫進暫存的訊息檔，署名也在這時放進去
- 3-3. DELEGATE 直接執行 `uv run <skill 目錄>/scripts/validate_commit_msg.py 訊息檔`：有 ERROR 就回到 3-2；沒有就到 3-4
- 3-4. WRITE 照 `templates/commit-confirmation.md` 的骨架填寫，參考 `templates/commit-confirmation.example.md`，貼出訊息檔全文，詢問使用者能不能 commit
- 3-5. READ 使用者的回覆，收到前停在這一步，依 `rules/commit-approval.md` 判斷：同意就到 3-6；要改訊息就回到 3-1；不做了就結束；沒有明確同意就回答問題，繼續停在這一步
- 3-6. DELEGATE 執行 `git commit -F 訊息檔`，訊息檔在使用者同意後不再修改；改舊訊息時的指令依 `rules/special-commits.md`
- 3-7. WRITE 告訴使用者 commit 的結果：失敗就附上錯誤並結束，不用 `--no-verify` 繞過；成功但還有下一組就回到 2-4；全部完成就結束

### Phase 4: 回答寫法的問題
- 4-1. WRITE 依 `rules/type-and-scope.md` 和 `rules/commit-message.md` 回答使用者的問題並結束
