# 在其他電腦使用：fridge-chef、shopping-list

https://github.com/lin/my-skills 上已經是最新的內容。其他電腦要先裝好 Node.js，再執行下面的指令。

## 第一次安裝

```bash
npx skills add lin/my-skills -g -a claude-code -s fridge-chef -s shopping-list
```

`-g` 是所有專案都能用；只要裝在目前的專案，就拿掉 `-g`。

## 之後更新

```bash
npx skills update -g fridge-chef shopping-list
```

如果 repo 是私人的，那台電腦要先設定好 GitHub 的 SSH 金鑰，並把 `lin/my-skills` 換成 `git@github.com:lin/my-skills.git`。
