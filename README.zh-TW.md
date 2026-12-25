<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/logo-dark.svg">
    <img src="assets/brand/logo.svg" alt="chuuni-titles" width="440">
  </picture>
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <strong>繁體中文</strong> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center">
  <a href="https://github.com/owoevan-dev/chuuni-titles/actions/workflows/tests.yml"><img src="https://github.com/owoevan-dev/chuuni-titles/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-111111" alt="Licence: MIT"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-111111" alt="Python 3.10 or newer">
  <a href="https://github.com/owoevan-dev/music-skill"><img src="https://img.shields.io/badge/music--skill-0.18%2B-111111" alt="music-skill 0.18 or newer"></a>
</p>

<p align="center"><strong>這是示範用的專案：一個完整、可以照著寫的 music-skill 插件。</strong></p>

它做的事很簡單：用 [music-skill](https://github.com/owoevan-dev/music-skill/blob/main/README.zh-TW.md) 做的每首新曲子，除了原本的曲名，再多取一個日系中二曲名，短得像歌名，浮誇到底。原本的曲名和音樂都不會變。

| 曲子寫的是 | 中二曲名 |
|---|---|
| 黑咖啡 | 漆黑覺醒 |
| 會議室的冷氣 | 永久凍土的女帝 |
| 微波爐 | 禁忌的六十秒 |
| 末班車 | 終焉鋼獸 |
| 冰箱深處的布丁 | 甦醒吧，黃金魔神 |
| 停在十七樓的電梯 | 第十七之門 |

這六個出自插件附的十八個例子，只用來示範調調；agent 會替你的每首曲子另外取一個。

## 它能做什麼

- **語言跟著曲名走**：原本的曲名是什麼語言，中二曲名就用什麼語言。例子有英文、繁體中文、簡體中文、日文、韓文五種，其他語言會顯示英文例子。
- **以你的要求為準**：想要什麼字眼、風格或別的語言，跟 agent 說就好。
- **自動、先問、關掉**：每首都取、你同意才取，或完全不取，[跟 agent 說一聲](#using)就能換。
- **只在你的電腦上跑**：不連網，不需要其他套件，也不會改你的專案。中二曲名由 agent 寫進專案的 `comment`。

## 快速開始

1. 先裝好 [music-skill](https://github.com/owoevan-dev/music-skill/blob/main/README.zh-TW.md) 0.18.0 以上的版本。
2. 跟你的 agent 說：

   > 安裝 music-skill 插件 https://github.com/owoevan-dev/chuuni-titles 的 v1.0.0，並啟用它的程式。以後每首新曲子都直接用它多取一個曲名，不用問我；這件事也記進我給你的固定指示，之後的對話才會照做。

3. 照常請 agent 做曲子。交件時，它會把兩個曲名都告訴你。

## 運作方式

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow.zh-TW-dark.svg">
    <img src="docs/images/flow.zh-TW.svg" alt="曲名、抽例子、寫、放好" width="830">
  </picture>
</p>

<details>
<summary><b>指令和它印出的內容</b></summary>

```text
python "<skill>/scripts/studio.py" run chuuni-titles title --title "雨後的便利商店" --config ~/.music-skill/titles-enabled.json
```

```text
參考這種調調，替「雨後的便利商店」另取一個日系中二曲名（例子第 1 組，共 3 組）
  熬夜：吞噬黎明
  消失的遙控器：虛空Paradox
  理髮師的剪刀：斷罪雙刃
  洗衣機：純白漩渦《Weisser Mahlstrom》
  星期一早晨：灰燼黎明·第零樂章
  黑咖啡：漆黑覺醒
```

後面接著六條原則。同一個曲名每次都抽到同樣的六個例子，用 `--draw 2` 和 `--draw 3` 可以抽到另外十二個。`--language` 用來指定曲名的語言，不寫就看曲名的文字判斷。

</details>

## 自己動手做一個

想寫會執行程式的插件，可以從這幾個檔案抄起。程式用 Python 寫成，不到一百行。

| 檔案 | 裡面有什麼 |
|---|---|
| [music-skill-plugin.json](music-skill-plugin.json) | 清單：指令和它的選項、用在流程的哪一步、每個要安裝的檔案的雜湊 |
| [plugin_entry.py](plugin_entry.py) | 程式：讀工作檔、只做一件事、留下結果；做不了時，用一句話說清楚該怎麼改 |
| [titles.json](titles.json) | 資料：五種語言的例子和原則。換掉它們，就是另一種調調 |
| [tests/test_titles.py](tests/test_titles.py) | 測試：沒有 music-skill 也能跑 |
| [plugins.md](https://github.com/owoevan-dev/music-skill/blob/main/skills/music-production/references/plugins.md) | music-skill 的插件指南（英文） |

改過之後，在插件的資料夾裡重算雜湊，再跑測試（`<skill>` 是 music-skill 的資料夾，見[手動安裝](#install)）：

```text
python "<skill>/scripts/studio.py" plugin check . --write-files
python -m unittest discover -s tests
```

## 更多內容

<a id="install"></a>

<details>
<summary><b>手動安裝</b></summary>

`<skill>` 是 music-skill 裝在你電腦上的資料夾，例如 `$HOME/.claude/skills/music-production`；`<config.json>` 是它安裝時寫好的設定檔，例如 `~/.music-skill/local-config.json`。下面這一行還不會安裝：它會顯示這個插件是什麼、會裝哪些檔案，最後告訴你怎麼安裝這個 commit 對應的版本，照著做就裝好了。

```text
python "<skill>/scripts/studio.py" plugin add https://github.com/owoevan-dev/chuuni-titles@v1.0.0 --config <config.json> --output ~/.music-skill/with-titles.json
```

看過它的程式 [plugin_entry.py](plugin_entry.py) 之後，再啟用。`--code` 會讓它以你的權限執行（每個插件都一樣）：

```text
python "<skill>/scripts/studio.py" plugin enable chuuni-titles --code --config ~/.music-skill/with-titles.json --output ~/.music-skill/titles-enabled.json
```

之後改用 `~/.music-skill/titles-enabled.json`：把它的路徑告訴你的 agent（固定指示裡寫著舊的設定檔，就一起改掉），或把 `MUSIC_SKILL_CONFIG` 設成它的完整路徑。

</details>

<a id="using"></a>

<details>
<summary><b>自動、先問、關掉</b></summary>

**自動**：[快速開始](#快速開始)那句話就是要 agent 這樣設定，它會把這件事記進你給它的固定指示（`CLAUDE.md` 或 `AGENTS.md`）。插件是你自己裝的話，把這段貼進去：

```text
用 music-skill 做的每一首新曲子，只要插件 chuuni-titles 有啟用：曲名定下來後，不用問我，直接執行它的 title 指令，
把曲名傳給 --title，把曲名所用語言的代碼（例如 zh-TW）傳給 --language。參考它的調調，自己用同一種語言替曲子寫第二個曲名。
原本的曲名不變。在 compose.py 裡，存檔之前把第二個曲名寫進 song.project['comment']，接在原有的 comment 後面，交件時兩個曲名
都告訴我。我對某一首另有交代時，那一首以我的交代為準。
```

**先問**：固定指示裡沒提到它的話，agent 也會先問你。要改成先問，就跟 agent 說：

> 替曲子取中二曲名之前先問我，把我的固定指示也改成這樣。

**關掉**：跟 agent 說把它關掉。或自己寫出一份停用它的設定檔，之後改用那一份：

```text
python "<skill>/scripts/studio.py" plugin disable chuuni-titles --config ~/.music-skill/titles-enabled.json --output ~/.music-skill/titles-off.json
```

</details>

<details>
<summary><b>限制</b></summary>

- 曲名好不好笑，要看 agent 用的模型。不滿意，就請它再寫一個。
- 它不會查曲名有沒有人用過。這類曲名很容易撞名，發表前先查一下。
- 啟用之後，它的程式以你的權限執行，沒有沙盒隔離。

</details>

例子和哪個作品撞名，或哪裡讀起來不自然，歡迎開 [issue](https://github.com/owoevan-dev/chuuni-titles/issues)。

## 授權

[MIT](LICENSE)。logo 的文字取自 Noto Serif TC 的字形（SIL Open Font License）。
