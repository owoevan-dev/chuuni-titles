# chuuni-titles

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[music-skill](https://github.com/owoevan-dev/music-skill) 的插件，替每首新曲子在原本的曲名之外，再取一個日系中二曲名：短得像歌名，浮誇到底。

| 曲子 | 第二個曲名 |
| --- | --- |
| 雨後的便利商店 | 倒懸的不夜城 |
| 貓咪午睡 | 琥珀暴君的休戰協定 |
| 洗衣日 | 千旗凱旋 |

這裡的中二，就是一本正經地把曲子裡的東西寫成神話：積水裡的便利商店，是倒懸的不夜城；貓闔上琥珀色的眼睛，是暴君簽下了休戰協定；晾在陽台的衣服，是凱旋的千面戰旗。

這是個玩笑，故意做得這麼傻。它同時也是一個完整的、會執行程式的 music-skill 插件，程式用 Python 寫成，不到一百行，想自己寫插件時可以拿來讀。

## 它做什麼

它只有一個指令：給你看這種調調。它依曲名抽出六個例子，後面接著六條命名原則。它自己不產生曲名，也沒有要填空的範本：你的 agent（或你自己）讀完，替這首曲子自己寫一個。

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

接下來就是那六條原則。全部內容會存在這次執行產生的資料夾裡，檔名是 `titles.txt`。

- **曲子原本的曲名不變**。第二個曲名由寫的人加進專案的 `comment`，那個欄位不影響演奏，所以音樂不會變。插件本身不會改任何專案。
- **用你的語言**。你用什麼語言跟 agent 說話，第二個曲名就用什麼語言，不管曲子原本的曲名是哪種語言。agent 會把你的語言告訴指令（例如 `--language zh-TW`）。
- **以你的要求為準**。想要什麼字眼、風格或語言，跟 agent 說就好。
- 同一個曲名每次都抽到同樣六個例子。`--draw 2` 和 `--draw 3` 是另外十二個。
- 例子有英文、繁體中文、簡體中文、日文、韓文五種，agent 告訴它哪一種就用哪一種。其他語言會顯示英文例子：例子只用來示範調調，換成別的語言也通。沒有告訴它語言時，就看曲名的文字：有假名用日文，有韓文字母用韓文，兩者都沒有但有漢字用繁體中文，其餘用英文。
- 不連網、不需要其他套件，只寫進那次執行的資料夾。

## 安裝

需要 music-skill 0.18.0 以上（0.17 會拒絕它，錯誤訊息提到 `provides.commands.title`）。直接跟你的 agent 說：

> 安裝 music-skill 插件 https://github.com/owoevan-dev/chuuni-titles 的 v1.0.0，並啟用它的程式。以後每首新曲子都直接用它多取一個曲名，不用問我；這件事也記進我給你的固定指示，之後的對話才會照做。

這樣就好了，之後 agent 會自動替每首新曲子多取一個中二曲名。想改成每次先問你，或想關掉，看[三種用法](#三種用法)。

或自己來。`<skill>` 是 music-skill 裝在你電腦上的資料夾，例如 `$HOME/.claude/skills/music-production`（PowerShell 和 bash 都認得 `$HOME`）；`<config.json>` 是它安裝時寫好的設定檔，例如 `~/.music-skill/local-config.json`。下面這一行還不會安裝：它會顯示這個插件是什麼、會裝哪些檔案，最後告訴你怎麼安裝這個確切版本。通常是再執行一行指令，照著做就裝好了。

```text
python "<skill>/scripts/studio.py" plugin add https://github.com/owoevan-dev/chuuni-titles@v1.0.0 --config <config.json> --output ~/.music-skill/with-titles.json
```

裝好之後，請先看過它的程式 [plugin_entry.py](plugin_entry.py)，再啟用。`--code` 會讓它以你的權限執行（每個插件都一樣）：

```text
python "<skill>/scripts/studio.py" plugin enable chuuni-titles --code --config ~/.music-skill/with-titles.json --output ~/.music-skill/titles-enabled.json
```

之後改用 `~/.music-skill/titles-enabled.json`：把它告訴你的 agent，或把 `MUSIC_SKILL_CONFIG` 設成它的完整路徑。你原本的設定檔不會被改動。

## 三種用法

**自動**：新曲子的曲名一定下來，就直接多取一個，不會問你。上面那句話就是要 agent 這樣設定：它會把這件事記進你給它的固定指示（`CLAUDE.md` 或 `AGENTS.md`）。插件是你自己裝的話，把這段貼進去：

```text
用 music-skill 做的每一首新曲子，只要插件 chuuni-titles 有啟用：曲名定下來後，不用問我，直接執行它的 title 指令，
把曲名傳給 --title，把我說的語言的代碼（例如 zh-TW）傳給 --language。參考它的調調，自己用我的語言替曲子寫第二個曲名。
原本的曲名不變。在 compose.py 裡，存檔之前把第二個曲名寫進 song.project['comment']，接在原有的 comment 後面，交件時兩個曲名
都告訴我。
```

**先問我**：每首曲子 agent 都會先問，你同意才取。固定指示裡沒有提到它的話，也是這樣。要改成先問，就跟 agent 說：

> 替曲子取中二曲名之前先問我，把我的固定指示也改成這樣。

**關掉**：跟 agent 說把它關掉。或自己寫出一份停用它的設定檔，之後改用那一份：

```text
python "<skill>/scripts/studio.py" plugin disable chuuni-titles --config ~/.music-skill/titles-enabled.json --output ~/.music-skill/titles-off.json
```

它還裝著，改回 `titles-enabled.json` 就又開了。

已經做好的曲子也可以取，跟 agent 說要一個中二曲名就好。想自己取，就執行[它做什麼](#它做什麼)裡的指令來看例子和原則，再把取好的名字接在專案 `comment` 原有的內容後面。

## 當成範例來讀

| 檔案 | 看什麼 |
| --- | --- |
| [music-skill-plugin.json](music-skill-plugin.json) | 清單（manifest）：一個指令、它的選項、它幫的是流程的哪一步、插件需要什麼、每個安裝檔案的雜湊 |
| [plugin_entry.py](plugin_entry.py) | 讀工作檔、只做一件事、不能做時用一句話說清楚該怎麼改、留下 `result.json` |
| [titles.json](titles.json) | 放在程式旁邊的資料：五種語言的標題、例子和命名原則 |
| [tests/test_titles.py](tests/test_titles.py) | 不需要 music-skill，照它的方式執行一份裝好的插件 |
| [.gitattributes](.gitattributes) | 在每個系統上都用 LF 換行，雜湊在 Windows 上才會一致 |

介面說明在 music-skill 的指南：[Plugins](https://github.com/owoevan-dev/music-skill/blob/main/skills/music-production/references/plugins.md)（英文）。改過之後，在你自己的那份原始碼資料夾裡執行（裝好的那份沒有測試）：

```text
python "<skill>/scripts/studio.py" plugin check . --write-files
python -m unittest discover -s tests
```

第一行會把安裝檔案的雜湊重新寫進清單。改過的插件要換新的版本號。

## 關於例子

一共十八個，都是為這個插件寫的。借的是這種文體的語氣，沒有刻意取自任何作品的名稱、角色或招式；如果發現哪一個其實出自大家認得的作品，請開 issue，我會拿掉。這麼短又這麼浮誇的名字難免有人用過，有幾個也剛好是別人的曲名、遊戲名或武器名，所以發表之前，先查一下你要用的曲名。夠不夠浮誇看個人口味，這些是照作者的口味寫的。

## 授權

[MIT](LICENSE)
