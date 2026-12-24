# chuuni-titles

[English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[music-skill](https://github.com/owoevan-dev/music-skill) 的插件：在原有曲名之外，给每首新曲子再起一个日系中二曲名，短得像歌名，浮夸到底。

| 曲子 | 第二个曲名 |
| --- | --- |
| 雨后的便利店 | 倒悬的不夜城 |
| 猫咪午睡 | 琥珀暴君的停战协定 |
| 洗衣日 | 千旗凯旋 |

这里的中二，就是一本正经地把曲子里的东西写成神话：积水里的便利店，是倒悬的不夜城；猫合上琥珀色的眼睛，是暴君签下了停战协定；晾在阳台上的衣服，是凯旋的千面战旗。

这是个玩笑，故意做得这么傻。它同时也是一个完整的、会运行代码的 music-skill 插件，程序用 Python 写成，不到一百行，想自己写插件时可以拿来读。

## 它做什么

它只有一条命令：给你看这种调调。它按曲名抽出六个例子，后面跟着六条起名原则。它自己不生成曲名，也没有要填空的模板：你的 agent（或你自己）读完后，专门为这首曲子写一个。

```text
python "<skill>/scripts/studio.py" run chuuni-titles title --title "雨后的便利店" --language zh-CN --config ~/.music-skill/titles-enabled.json
```

```text
参考这种调调，给“雨后的便利店”另起一个日系中二曲名（例子第 1 组，共 3 组）
  午后雷阵雨：苍天恸哭
  停在十七楼的电梯：第十七之门
  冰箱深处的布丁：苏醒吧，黄金魔神
  会议室的空调：永久冻土的女帝
  红绿灯：翠与绯的协奏曲
  熬夜：吞噬黎明
```

接下来就是那六条原则。全部内容会保存在这次执行生成的文件夹里，文件名是 `titles.txt`。

- **曲子原来的曲名不变**。第二个曲名由写的人加进项目的 `comment`，那个字段不影响演奏，所以音乐不会变。插件本身不会改动任何项目。
- **用你的语言**。你用什么语言跟 agent 说话，第二个曲名就用什么语言，不管曲子原来的曲名是哪种语言。agent 会通过命令行参数指定你使用的语言（例如 `--language zh-CN`）。
- **以你的要求为准**。想要什么字眼、风格或语言，跟 agent 说就好。
- 同一个曲名每次都抽到同样六个例子。`--draw 2` 和 `--draw 3` 是另外十二个。
- 例子有英文、繁体中文、简体中文、日文、韩文五种，agent 告诉它哪一种就用哪一种。其他语言会显示英文例子：例子只用来示范调调，换成别的语言也通。没有告诉它语言时，就看曲名的文字：有假名用日文，有韩文字母用韩文，两者都没有但有汉字用繁体中文，其余用英文。
- 不联网，不需要其他软件包，只写进那次执行的文件夹。

## 安装

需要 music-skill 0.18.0 及以上版本（0.17 会拒绝它，错误信息提到 `provides.commands.title`）。直接跟你的 agent 说：

> 安装 music-skill 插件 https://github.com/owoevan-dev/chuuni-titles 的 v1.0.0，并启用它的程序。以后每首新曲子都直接用它多起一个曲名，不用问我；这件事也记进我给你的固定指示，之后的对话才会照做。

这样就好了，之后 agent 会自动给每首新曲子多起一个中二曲名。想改成每次先问你，或者想关掉，看[三种用法](#三种用法)。

或者自己来。`<skill>` 是 music-skill 装在你电脑上的文件夹，例如 `$HOME/.claude/skills/music-production`（PowerShell 和 bash 都认得 `$HOME`）；`<config.json>` 是它安装时写好的配置文件，例如 `~/.music-skill/local-config.json`。下面这一行还不会安装：它会显示这个插件是什么、会装哪些文件，最后告诉你怎么安装这个提交对应的版本。通常是再执行一行命令，照着做就装好了。

```text
python "<skill>/scripts/studio.py" plugin add https://github.com/owoevan-dev/chuuni-titles@v1.0.0 --config <config.json> --output ~/.music-skill/with-titles.json
```

装好之后，请先读一下它的源码 [plugin_entry.py](plugin_entry.py)，再启用。`--code` 表示让它以你的权限执行（每个插件都一样）：

```text
python "<skill>/scripts/studio.py" plugin enable chuuni-titles --code --config ~/.music-skill/with-titles.json --output ~/.music-skill/titles-enabled.json
```

之后改用 `~/.music-skill/titles-enabled.json`：把它告诉你的 agent，或者把 `MUSIC_SKILL_CONFIG` 设成它的完整路径。你原来的配置文件不会被改动。

## 三种用法

**自动**：新曲子的曲名一定下来，就直接多起一个，不会问你。上面那句话就是让 agent 这么设置：它会把这件事记进你给它的固定指示（`CLAUDE.md` 或 `AGENTS.md`）。插件是你自己装的话，把这段贴进去：

```text
用 music-skill 做的每一首新曲子，只要插件 chuuni-titles 已启用：曲名定下来后，不用问我，直接执行它的 title 命令，
把曲名传给 --title，把我使用的语言的代码（例如 zh-CN）传给 --language。参考它的调调，自己用我的语言给曲子写第二个曲名。
原来的曲名不变。在 compose.py 里，保存项目之前把第二个曲名写进 song.project['comment']，接在原有的 comment 后面，交付时
两个曲名都告诉我。
```

**先问我**：每首曲子 agent 都会先问，你同意才起。固定指示里没有提到它的话，也是这样。要改成先问，就跟 agent 说：

> 给曲子起中二曲名之前先问我，把我的固定指示也改成这样。

**关掉**：跟 agent 说把它关掉。或者自己写出一份停用它的配置文件，之后改用那一份：

```text
python "<skill>/scripts/studio.py" plugin disable chuuni-titles --config ~/.music-skill/titles-enabled.json --output ~/.music-skill/titles-off.json
```

它还装着，改回 `titles-enabled.json` 就又开了。

已经做好的曲子也可以起，跟 agent 说要一个中二曲名就好。想自己起，就执行[它做什么](#它做什么)里的命令来看例子和原则，再把起好的名字接在项目 `comment` 原有的内容后面。

## 当成范例来读

| 文件 | 看什么 |
| --- | --- |
| [music-skill-plugin.json](music-skill-plugin.json) | 清单（manifest）：一条命令、它的选项、它在工作流程的哪个环节起作用、插件需要什么、每个安装文件的哈希 |
| [plugin_entry.py](plugin_entry.py) | 读任务文件、只做一件事、不能做时用一句话说清楚该怎么改、留下 `result.json` |
| [titles.json](titles.json) | 放在程序旁边的数据：五种语言的标题、例子和起名原则 |
| [tests/test_titles.py](tests/test_titles.py) | 不用装 music-skill，就能按它的方式运行一份装好的插件副本 |
| [.gitattributes](.gitattributes) | 在每个系统上都用 LF 换行，哈希在 Windows 上才会一致 |

接口说明在 music-skill 的指南里：[Plugins](https://github.com/owoevan-dev/music-skill/blob/main/skills/music-production/references/plugins.md)（英文）。改过之后，在你本地的代码仓库目录下执行（装好的那份没有测试）：

```text
python "<skill>/scripts/studio.py" plugin check . --write-files
python -m unittest discover -s tests
```

第一行会把安装文件的哈希重新写进清单。改过的插件要换新的版本号。

## 关于例子

一共十八个，都是为这个插件写的。借的是这种文体的语气，没有刻意取自任何作品的名称、角色或招式；如果发现哪一个其实出自大家熟悉的作品，请开 issue，我会拿掉。这么短又这么浮夸的名字难免有人用过，有几个也刚好是别人的曲名、游戏名或武器名，所以发布之前，先查一下你要用的曲名。够不够浮夸看个人口味，这些是按作者的口味写的。

## 许可证

[MIT](LICENSE)
