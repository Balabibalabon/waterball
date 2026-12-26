# 引用官方說法

## Rule 1: 官方說法和一般建議分開寫，看得出是哪一種

- 強度：Must
- 寫「Design Council 認為」之前，先在 `references/framework.md` 找到那一段；找不到就寫「一般實務上」。
- 使用者可能把內容轉述成「官方框架」，混在一起會讓使用者說錯。

### Good Example
兩種說法分得清楚。

```text
Design Council 說 Discover 是理解問題，而不是假設問題。一般實務上，可以先訪談 5 到 8 位。
```

### Bad Example
訪談幾位不是官方說的，卻寫成官方的要求。

```text
Design Council 要求在 Discover 訪談 5 到 8 位。
```

## Rule 2: 引用官方內容時標明來源和授權

- 強度：Must
- 使用者要出處時，附上 `references/sources.md` 裡對應的網址。
- 官方內容採 CC BY 4.0，轉載或改寫都要標明 Design Council。

### Good Example
看得出改寫自哪裡，也找得到原文。

```text
改寫自 Design Council, "Framework for Innovation"（https://www.designcouncil.org.uk/resources/framework-for-innovation/），CC BY 4.0
```

### Bad Example
沒有標題和網址，找不到原文。

```text
資料來自網路
```

## Rule 3: 挑戰橫跨多個組織時，告訴使用者有另一個官方框架

- 強度：Must
- 氣候、生物多樣性或跨部門的大挑戰，介紹「系統化設計框架」（Systemic Design Framework）並附上網址：https://www.designcouncil.org.uk/resources/systemic-design-framework/
- 雙鑽石仍然可以處理其中範圍明確的小問題；不說明那個框架的六個原則和工具，因為原始頁面的文字沒有列出。

### Good Example
指出更合適的框架，也說明這裡能幫什麼。

```text
整個流域的淹水牽涉很多機關，Design Council 另有系統化設計框架處理這類挑戰：https://www.designcouncil.org.uk/resources/systemic-design-framework/ 。如果先處理「居民收不到淹水警報」，可以用雙鑽石。
```

### Bad Example
直接套用雙鑽石，使用者不知道有更合適的框架。

```text
整個流域的淹水牽涉很多機關，我們從 Discover 開始。
```
