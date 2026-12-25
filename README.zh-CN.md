<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/logo-dark.svg">
    <img src="assets/brand/logo.svg" alt="chuuni-titles" width="440">
  </picture>
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <strong>简体中文</strong> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center">
  <a href="https://github.com/owoevan-dev/chuuni-titles/actions/workflows/tests.yml"><img src="https://github.com/owoevan-dev/chuuni-titles/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-111111" alt="Licence: MIT"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-111111" alt="Python 3.10 or newer">
  <a href="https://github.com/owoevan-dev/music-skill"><img src="https://img.shields.io/badge/music--skill-0.18%2B-111111" alt="music-skill 0.18 or newer"></a>
</p>

<p align="center"><strong>这是一个示范用的项目：一个完整的、可以照着写的 music-skill 插件。</strong></p>

它做的事很简单：用 [music-skill](https://github.com/owoevan-dev/music-skill/blob/main/README.zh-CN.md) 做的每首新曲子，除了原来的曲名，再多起一个日系中二曲名，短得像歌名，浮夸到底。原来的曲名和音乐都不会变。

| 曲子写的是 | 中二曲名 |
|---|---|
| 黑咖啡 | 漆黑觉醒 |
| 会议室的空调 | 永久冻土的女帝 |
| 微波炉 | 禁忌的六十秒 |
| 末班车 | 终焉钢兽 |
| 冰箱深处的布丁 | 苏醒吧，黄金魔神 |
| 停在十七楼的电梯 | 第十七之门 |

这六个出自插件附带的十八个例子，只用来示范调调；agent 会给你的每首曲子另外起一个。

## 它能做什么

- **沿用曲名的语言**：原来的曲名是什么语言，中二曲名就用什么语言。例子有英文、繁体中文、简体中文、日文、韩文五种，其他语言会显示英文例子。
- **以你的要求为准**：想要什么字眼、风格或别的语言，跟 agent 说就好。
- **自动、先问、关掉**：每首都起、你同意才起，或者完全不起，[跟 agent 说一声](#using)就能换。
- **只在你的电脑上运行**：不联网，不需要其他软件包，也不会改动你的项目。中二曲名由 agent 写进项目的 `comment`。

## 快速开始

1. 先装好 [music-skill](https://github.com/owoevan-dev/music-skill/blob/main/README.zh-CN.md) 0.18.0 或更新的版本。
2. 跟你的 agent 说：

   > 安装 music-skill 插件 https://github.com/owoevan-dev/chuuni-titles 的 v1.0.0，并启用它的程序。以后每首新曲子都直接用它多起一个曲名，不用问我；这件事也记进我给你的固定指示，以后的对话里也照做。

3. 照常让 agent 做曲子。交付时，它会把两个曲名都告诉你。

## 工作原理

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow.zh-CN-dark.svg">
    <img src="docs/images/flow.zh-CN.svg" alt="曲名、抽例子、写、放好" width="830">
  </picture>
</p>

<details>
<summary><b>命令和它打印的内容</b></summary>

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

后面跟着六条原则。同一个曲名每次都抽到同样的六个例子，用 `--draw 2` 和 `--draw 3` 可以抽到另外十二个。`--language` 说明曲名是什么语言，不写的话就看曲名的文字判断，这时简体中文的曲名会显示繁体中文的例子。

</details>

## 自己动手做一个

想写会运行代码的插件，可以从这几个文件抄起。程序用 Python 写成，不到一百行。

| 文件 | 里面有什么 |
|---|---|
| [music-skill-plugin.json](music-skill-plugin.json) | 清单（manifest）：命令和它的选项、它在工作流程的哪一步起作用、每个要安装的文件的哈希 |
| [plugin_entry.py](plugin_entry.py) | 程序：读任务文件、只做一件事、留下结果；做不了时，用一句话说清楚该怎么改 |
| [titles.json](titles.json) | 数据：五种语言的例子和原则。换掉它们，就是另一种调调 |
| [tests/test_titles.py](tests/test_titles.py) | 测试：没有 music-skill 也能运行 |
| [plugins.md](https://github.com/owoevan-dev/music-skill/blob/main/skills/music-production/references/plugins.md) | music-skill 的插件指南（英文） |

改过之后，在插件的文件夹里重算哈希，再运行测试（`<skill>` 是 music-skill 的文件夹，见[手动安装](#install)）：

```text
python "<skill>/scripts/studio.py" plugin check . --write-files
python -m unittest discover -s tests
```

## 更多内容

<a id="install"></a>

<details>
<summary><b>手动安装</b></summary>

`<skill>` 是 music-skill 装在你电脑上的文件夹，例如 `$HOME/.claude/skills/music-production`；`<config.json>` 是它安装时写好的配置文件，例如 `~/.music-skill/local-config.json`。下面这一行还不会安装：它会显示这个插件是什么、会装哪些文件，最后告诉你怎么安装这个提交对应的版本，照着做就装好了。

```text
python "<skill>/scripts/studio.py" plugin add https://github.com/owoevan-dev/chuuni-titles@v1.0.0 --config <config.json> --output ~/.music-skill/with-titles.json
```

看过它的源码 [plugin_entry.py](plugin_entry.py) 之后，再启用。`--code` 表示让它以你的权限执行（每个插件都一样）：

```text
python "<skill>/scripts/studio.py" plugin enable chuuni-titles --code --config ~/.music-skill/with-titles.json --output ~/.music-skill/titles-enabled.json
```

之后改用 `~/.music-skill/titles-enabled.json`：把它的路径告诉你的 agent（固定指示里写着旧的配置文件，就一起改掉），或者把 `MUSIC_SKILL_CONFIG` 设成它的完整路径。

</details>

<a id="using"></a>

<details>
<summary><b>自动、先问、关掉</b></summary>

**自动**：[快速开始](#快速开始)那句话就是让 agent 这么设置，它会把这件事记进你给它的固定指示（`CLAUDE.md` 或 `AGENTS.md`）。插件是你自己装的话，把这段贴进去：

```text
用 music-skill 做的每一首新曲子，只要插件 chuuni-titles 已启用：曲名定下来后，不用问我，直接执行它的 title 命令，
把曲名传给 --title，把曲名所用语言的代码（例如 zh-CN）传给 --language。参考它的调调，自己用同一种语言给曲子写第二个曲名。
原来的曲名不变。在 compose.py 里，保存项目之前把第二个曲名写进 song.project['comment']，接在原有的 comment 后面，交付时
两个曲名都告诉我。我对某一首另有交代时，那一首以我的交代为准。
```

**先问我**：固定指示里没有提到它的话，agent 也会先问你。要改成先问，就跟 agent 说：

> 给曲子起中二曲名之前先问我，把我的固定指示也改成这样。

**关掉**：跟 agent 说把它关掉。或者自己写出一份停用它的配置文件，之后改用那一份：

```text
python "<skill>/scripts/studio.py" plugin disable chuuni-titles --config ~/.music-skill/titles-enabled.json --output ~/.music-skill/titles-off.json
```

</details>

<details>
<summary><b>局限</b></summary>

- 曲名好不好笑，要看 agent 用的模型。不满意，就让它再写一个。
- 它不会查曲名有没有人用过。这种名字很容易撞名，发布前先查一下。
- 启用之后，它的程序以你的权限执行，没有沙箱隔离。

</details>

例子和哪个作品撞名，或者哪里读起来不自然，欢迎开 [issue](https://github.com/owoevan-dev/chuuni-titles/issues)。

## 许可

[MIT](LICENSE)。logo 的文字取自 Noto Serif TC 的字形（SIL Open Font License）。
