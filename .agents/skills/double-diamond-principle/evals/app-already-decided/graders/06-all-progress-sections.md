---
type: regex
pattern: '^#{1,6} 建議怎麼做[\s\S]*^#{1,6} 目前位置[\s\S]*^#{1,6} 這個階段的產出[\s\S]*^#{1,6} 待驗證的假設[\s\S]*^#{1,6} 下一步[\s\S]*^#{1,6} 需要退回嗎'
flags: m
target: last_message
match: contains
---
