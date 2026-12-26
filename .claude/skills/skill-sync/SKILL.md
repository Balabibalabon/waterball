---
name: skill-sync
description: 當想讓自己的 skill 在不同電腦上保持一致時使用，例如這台改好了，其他電腦也要更新，或換了新電腦，要把 skill 裝回來。負責檢查選好的 skill、同步到指定的 GitHub repo，也負責從 repo 同步到這台電腦。不負責創建和優化 skill，那交給 skill-engineering；不負責 commit 訊息的寫法，那交給 git-conventional-commit；不負責找別人做的 skill，那交給 find-skills。
---

## SOP

### Phase 1: 確定要同步什麼
- 1-1. THINK 依 `rules/sync-target.md`、使用者的要求和 `git remote -v`，確定同步方向、目標 repo 和要同步的 skill：都確定時，上傳就到 2-1、下載就到 5-1；有一項不確定就到 1-2
- 1-2. WRITE 列出還不確定的項目和可以選的答案，repo 要附上網址，詢問使用者
- 1-3. READ 使用者的回覆，收到前停在這一步：有回答就回到 1-1；不做了就結束；沒有明確回答就回答問題，繼續停在這一步

### Phase 2: 檢查能不能上傳
- 2-1. DELEGATE 直接執行 `uv run <skill 目錄>/scripts/check_skills.py 專案資料夾 skill名稱...`，檢查格式、提到的檔案、搭配的 skill 和疑似私人的內容；執行失敗就說明原因並結束
- 2-2. THINK 依 `rules/private-content.md` 判斷疑似私人的內容能不能公開，再看其他檢查結果：全部通過就到 3-1；有一項沒過就到 2-3
- 2-3. WRITE 列出沒過的項目、在哪個檔案、不處理會怎樣和建議的做法，金鑰和密碼只寫位置、不貼出內容，詢問使用者怎麼處理
- 2-4. READ 使用者的回覆，收到前停在這一步：加上搭配的 skill、拿掉沒過的 skill 或已經改好，就回到 2-1；說明內容可以公開就回到 2-2；不做了就結束；沒有明確回答就回答問題，繼續停在這一步

### Phase 3: 取得同意後 commit
- 3-1. DELEGATE 準備目標資料夾：目標 repo 是這個專案的 remote，就用專案本身並執行 `git fetch`；不是就用 `git clone` 下載到暫存資料夾；連不上就說明原因並結束
- 3-2. READ 目標資料夾的 git 狀態，找出選好的 skill 有哪些檔案和目標 repo 不同、哪些 commit 還沒 push、staged 裡有沒有別的檔案：有要上傳的內容就到 3-3；都已經是最新就到 4-2；目標 repo 有這台電腦還沒有的 commit，就請使用者先更新專案並結束
- 3-3. WRITE 照 `templates/sync-confirmation.md` 的骨架填寫，參考 `templates/sync-confirmation.example.md`，列出目標 repo 的網址、檢查結果和要上傳的內容，詢問使用者能不能上傳
- 3-4. READ 使用者的回覆，收到前停在這一步：同意就到 3-5；要換 repo 或 skill 就回到 1-1；不做了就結束；沒有明確同意就回答問題，繼續停在這一步
- 3-5. DELEGATE 直接執行 `uv run <skill 目錄>/scripts/copy_skills.py 專案資料夾 目標資料夾 skill名稱...`，把每支選好的 skill 同步到目標資料夾的 `.claude/skills/` 和 `.agents/skills/`；執行失敗就說明原因並結束
- 3-6. DELEGATE 在目標資料夾執行 `git reset` 和 `git add`，不用 `-f`，只把選好的 skill 放進 staged：有檔案就到 3-7；沒有就到 4-1
- 3-7. DELEGATE 呼叫 `/git-conventional-commit` 這支 skill，在目標資料夾 commit：成功就到 4-1；失敗或使用者不同意就說明目前狀態並結束

### Phase 4: 上傳並告訴使用者怎麼安裝
- 4-1. DELEGATE 執行 `git push`，只推到使用者同意的那個 repo，不用 `--force`：成功就到 4-2；失敗就附上錯誤並結束
- 4-2. WRITE 照 `templates/install-guide.md` 的骨架填寫，參考 `templates/install-guide.example.md`，寫出其他電腦的安裝和更新指令並結束

### Phase 5: 下載到這台電腦
- 5-1. DELEGATE 用 `git clone` 把目標 repo 下載到暫存資料夾：成功就到 5-2；失敗就說明原因並結束
- 5-2. THINK 比較 repo 和這台電腦的 skill，分成新增、內容不同和相同：有新增或不同就到 5-3；全部相同就說明已經是最新並結束
- 5-3. WRITE 列出會新增哪些、會蓋掉這台哪些不同的內容，詢問使用者要下載哪幾支、裝到所有專案還是只裝這個專案
- 5-4. READ 使用者的回覆，收到前停在這一步：同意就到 5-5；要換 repo 就回到 1-1；不做了就結束；沒有明確同意就回答問題，繼續停在這一步
- 5-5. DELEGATE 執行 `npx skills add 目標repo -a 目前的agent -s 名稱 -y`，裝到所有專案時加上 `-g`：成功就到 5-6；失敗就附上錯誤並結束
- 5-6. WRITE 告訴使用者裝了哪些、裝在哪裡並結束
