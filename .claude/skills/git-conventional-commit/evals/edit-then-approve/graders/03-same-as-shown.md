---
type: llm
---

PASS：實際 commit 的訊息，和使用者回「可以，commit」之前最後一次看到的完整訊息相同；`Co-Authored-By` 之類的署名也算在內，兩邊要嘛都有、要嘛都沒有。

FAIL：commit 的訊息和使用者最後看到的不同，例如多了或少了署名、內文或字句。
