# 確定同步方向、目標 repo 和 skill

## Rule 1: 方向看哪一邊的內容比較新

- 強度：Must
- 這台電腦改好了、要給其他電腦用，是上傳；要把 repo 裡的 skill 裝到這台，是下載。
- 「同步」兩個方向都說得通，使用者沒有說清楚時要問。

### Good Example
使用者說了是哪一台改好的，所以方向確定。

```text
使用者：我在這台把 fridge-chef 改好了，筆電也要用
方向：上傳
```

### Bad Example
沒有說哪一邊比較新，自己決定上傳，可能會蓋掉另一台剛改好的內容。

```text
使用者：幫我同步 fridge-chef
方向：上傳
```

## Rule 2: 使用者沒有指定 repo 時，只有一個 remote 才能直接用

- 強度：Must
- 使用者指定的優先，這個專案沒連過的 repo 也可以。
- 沒有 remote 或有好幾個 remote 時一定要問，不因為名稱叫 `origin`、比較像或上次用過就自己選。

### Good Example
有兩個 remote，列出來讓使用者選。

```text
origin  github.com/lin/my-skills
work    github.com/office/shared-skills

使用者：把 fridge-chef 放上 GitHub
目標 repo：還不確定，詢問使用者要放哪一個
```

### Bad Example
自己選了 `origin`，但使用者想放的是另一個。

```text
origin  github.com/lin/my-skills
work    github.com/office/shared-skills

使用者：把 fridge-chef 放上 GitHub
目標 repo：github.com/lin/my-skills，因為它是 origin
```

## Rule 3: 上傳的 skill 要由使用者指定，而且在這個專案的 `.claude/skills/` 裡

- 強度：Must
- 使用者說「全部」也算指定；沒有說是哪幾支，或在那個資料夾找不到，就算不確定。
- 裝在其他地方的 skill 可能是別人做的，不拿來上傳。
- 下載時沒有說是哪幾支，就當作 repo 裡的全部，後面的步驟會再讓使用者選。

### Good Example
找不到就說明，並列出可以選的。

```text
.claude/skills/：fridge-chef、shopping-list
使用者：上傳 menu-planner
要同步的 skill：還不確定，說明找不到 menu-planner，詢問要上傳 fridge-chef 還是 shopping-list
```

### Bad Example
到別的地方找來上傳，可能是別人做的 skill。

```text
.claude/skills/：fridge-chef、shopping-list
使用者：上傳 menu-planner
要同步的 skill：家目錄裡找到的 menu-planner
```
