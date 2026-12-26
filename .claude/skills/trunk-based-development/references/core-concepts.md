# 核心概念

路徑皆接在 `https://trunkbaseddevelopment.com` 之後。

- **定義**：開發者在**同一條叫 trunk 的分支**上協作（Git 社群自 2020 年起叫 `main`），**不留其他長期開發分支**，並用一組已文件化的技巧做到這件事，目的是**避免 merge hell、不弄壞建置**。`/`
- **Distance（距離）**：還沒進 trunk 的程式碼和整合好的產品之間的差距。延遲合併、建置壞掉都會拉大它。TBD 的一切做法都在縮短距離。`/5-min-overview/`
- **兩條鐵律**：永遠不弄壞建置（never break the build）；trunk 永遠可以上線（always release ready）。`/5-min-overview/`、`/observed-habits/`
- **層次**：穩固的基礎設施（VCS、工作站、IaC）→ TBD → CI → CD → Lean 實驗。上層建在下層之上。`/context/`
- **Wingerd & Seiwald（1998）的分支原則**：「Branch: only when necessary, on incompatible policy, late, and instead of freeze.」`/branch-for-release/`、`/alternative-branching-models/`
- **AI agents 改變的是規模，不是原則**：小改動、常整合進同一條 trunk、用快速建置驗證。`/5-min-overview/`
