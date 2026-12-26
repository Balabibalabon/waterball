# 在其他電腦使用：{{skill 名稱}}

{{repo 網址}} 上已經是最新的內容。其他電腦要先裝好 Node.js，再執行下面的指令。

## 第一次安裝

```bash
npx skills add {{擁有者/repo 名稱}} -g -a {{agent 名稱}} -s {{skill 名稱}}
```

`-g` 是所有專案都能用；只要裝在目前的專案，就拿掉 `-g`。

## 之後更新

```bash
npx skills update -g {{skill 名稱}}
```

如果 repo 是私人的，那台電腦要先設定好 GitHub 的 SSH 金鑰，並把 `{{擁有者/repo 名稱}}` 換成 `git@github.com:{{擁有者/repo 名稱}}.git`。
