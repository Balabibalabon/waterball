---
type: regex
pattern: '^#{1,6} (?!檢核摘要|發現|做得好的地方)'
flags: m
target: last_message
match: not_contains
---
