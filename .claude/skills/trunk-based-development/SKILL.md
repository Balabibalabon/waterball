---
name: trunk-based-development
description: 當團隊在討論分支策略，或不確定分支該怎麼開、怎麼合時使用，例如想換掉 GitFlow、PR 放太久、合併一直衝突、production bug 該在哪條分支修、大改動要不要開分支、release 前要不要 code freeze、feature flag 怎麼做、多個 AI agent 同時改同一個 repo，沒有提到 trunk-based 也適用。負責依 trunkbaseddevelopment.com 的 Trunk-Based Development（主幹開發）檢查現況、設計分支與發布流程，或給出處理步驟，並附上出處。不負責撰寫 commit message，那交給 git-conventional-commit。
---

## SOP

### Phase 1: 弄清楚要回答什麼
- 1-1. THINK 依 `rules/answer-mode.md` 判斷使用者的問題屬於哪一種模式：概念就到 2-1；設計、健檢或情境就到 1-2
- 1-2. THINK 依 `rules/missing-info.md` 找出還缺哪些會改變結論的資訊：有缺就到 1-3；不缺就到 2-1
- 1-3. WRITE 列出缺少的資訊，最多兩題，各附一句答案會怎麼影響結論，詢問使用者
- 1-4. READ 使用者的回覆，收到前停在這一步：有回答，或說不知道、想先看建議，就到 2-1，不知道的部分用假設並在回答裡寫明；換了問題就回到 1-1；不做了就結束；沒有明確回答就回答問題，繼續停在這一步

### Phase 2: 依網站內容寫出回答
- 2-1. READ 依 `rules/choose-reference.md` 選出的 `references/` 檔案，找出適用的做法和各自的頁面路徑：概念就到 2-3；其他模式就到 2-2
- 2-2. THINK 依 `rules/conclusion.md` 決定結論、要做的事和優先順序
- 2-3. THINK 依 `rules/citation.md`，逐項核對準備引用的原文、數字和頁面路徑，並分清楚是網站規定、舉例、預測還是一般實務
- 2-4. WRITE 只用核對過的內容輸出回答並結束：設計和健檢照 `templates/strategy-answer.md` 的骨架填寫，參考 `templates/strategy-answer.example.md`；情境照 `templates/situation-answer.md` 的骨架填寫，參考 `templates/situation-answer.example.md`；動筆前重新打開要用的骨架和範例，標題和順序照骨架，不自己增加段落；概念直接回答；使用者要求時才存成檔案
