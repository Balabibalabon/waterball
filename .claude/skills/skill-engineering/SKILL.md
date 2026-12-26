---
name: skill-engineering
description: 當要創建一支新 skill，或現有的 skill 結果不如預期、想找出原因並優化時使用。負責找根因、規劃、測試，並調度 form 和 derive 系列的 skill 完成。不自己撰寫 SOP、規則、樣板和腳本；只改其中一個部位時，直接用對應的 skill。
---

## SOP

### Phase 1: 找出根因
- 1-1. THINK 依使用者的要求，判斷這次是創建還是優化：創建就到 2-1；優化就到 1-2
- 1-2. THINK 依 `rules/root-cause.md`、使用者描述的問題和目標 skill 的所有檔案，找出問題是哪一句造成的
- 1-3. WRITE 照 `templates/root-cause-report.md` 的骨架填寫，參考 `templates/root-cause-report.example.md`，輸出根因報告，詢問使用者根因對不對
- 1-4. READ 使用者的回覆，收到前停在這一步：對就到 2-1；不對就回到 1-2；不做了就結束；沒有明確回答就回答問題，繼續停在這一步

### Phase 2: 規劃並取得同意
- 2-1. DELEGATE 創建時，呼叫 `/skill-form-description` 這支 skill，把需求寫成 name 和 description；優化時，根因和 description 有關才呼叫，無關就直接到 2-2
- 2-2. DELEGATE 呼叫 `/skill-form-sop` 這支 skill，依 description 和使用者的要求設計 SOP 草稿，優化時再加上確認過的根因報告；草稿先不寫進檔案
- 2-3. THINK 依 `rules/plan-parts.md`，決定草稿的每一步要不要規則、樣板或腳本，以及新版本不再需要哪些舊內容
- 2-4. WRITE 依 `rules/evaluation.md`，照 `templates/eval-case.md` 的骨架填寫，參考 `templates/eval-case.example.md`，把測試題目和評分標準寫進暫存資料夾；目標 skill 已經有測試就複製過來沿用；優化時一定要有一題重現根因報告裡的問題
- 2-5. WRITE 照 `templates/plan.md` 的骨架填寫，參考 `templates/plan.example.md`，輸出規劃和測試內容，詢問使用者能不能開始
- 2-6. READ 使用者的回覆，收到前停在這一步：同意就到 3-1；要調整就回到 2-1；發現根因不對就回到 1-2；不做了就結束；沒有明確同意就回答問題，繼續停在這一步

### Phase 3: 在複本裡完成新版本
- 3-1. DELEGATE 優化時，直接執行 `uv run <skill 目錄>/scripts/run_evals.py 原本的skill 測試資料夾 --only 重現問題的題目`，時間上限設 10 分鐘，確認這一題真的沒過：沒過就到 3-2；過了代表根因或題目不對，回到 1-2；執行失敗就說明原因並結束；創建就直接到 3-2
- 3-2. WRITE 在暫存資料夾建立新版本：優化時複製目標 skill 並拿掉規劃裡列出的舊內容，創建時開新的資料夾；接著寫入同意的 name 和 description；原本的 skill 在使用者收下之前都不動
- 3-3. DELEGATE 呼叫 `/skill-form-sop` 這支 skill，把同意的 SOP 寫進新版本
- 3-4. DELEGATE 依規劃逐項呼叫 `/skill-derive-rule`、`/skill-derive-template` 或 `/skill-derive-script` 這幾支 skill；只修改現有檔案的，改成呼叫 `/skill-form-rule`、`/skill-form-template` 或 `/skill-form-script` 這幾支 skill

### Phase 4: 測試並取得同意
- 4-1. DELEGATE 直接執行 `uv run <skill 目錄>/scripts/run_evals.py 新版本 測試資料夾`，時間上限設 10 分鐘，取得每一題的結果；執行失敗就說明原因並結束
- 4-2. THINK 依結果決定下一步：全部通過就到 4-3；沒通過就回到 3-3 修正新版本，最多重試三次；三次都沒通過就到 4-3 照實回報
- 4-3. WRITE 照 `templates/evaluation-report.md` 的骨架填寫，參考 `templates/evaluation-report.example.md`，輸出每一題的結果、根因報告裡的問題有沒有解決，以及改了什麼，詢問使用者要不要收下
- 4-4. READ 使用者的回覆，收到前停在這一步：收下就到 4-5；要再改就回到 2-1；不要就刪掉新版本並結束；沒有明確回答就回答問題，繼續停在這一步
- 4-5. WRITE 把新版本放到目標位置，測試放進它的 `evals/`；創建到這裡就結束，優化時先把原本的版本移到暫存資料夾，並詢問使用者要怎麼處理，預設是移除
- 4-6. READ 使用者的回覆，收到前停在這一步：沒有特別指定就移除原本的版本並結束；有指定就照做並結束
