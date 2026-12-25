<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/logo-dark.svg">
    <img src="assets/brand/logo.svg" alt="chuuni-titles" width="440">
  </picture>
</p>

<p align="center">
  <strong>English</strong> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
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

<p align="center"><strong>This is a demonstration project: one small, complete music-skill plugin to copy from.</strong></p>

What it does is simple. Every new piece made with [music-skill](https://github.com/owoevan-dev/music-skill) gets a second title beside its own, as short as a song's name and as wildly dramatic as Japanese *chuuni* gets. The piece keeps its own title, and not one note changes.

*Chuuni* is short for the Japanese *chūnibyō*, "eighth-grader syndrome": picture a kid who swears that a secret power lies sealed within.

| A piece about | Its chuuni title |
|---|---|
| black coffee | Jet-Black Awakening |
| the office air conditioner | Empress of the Permafrost |
| a microwave oven | Forbidden Sixty Seconds |
| the last train | Steel Beast of the End |
| the pudding at the back of the fridge | Awaken, Golden Fiend |
| a lift that stops at the seventeenth floor | The Seventeenth Gate |

These are six of the eighteen examples that come with the plugin. They only set the tone: your agent makes up a new title for each piece.

## What it can do

- **Follows the title's language**: the chuuni title is in the language of the piece's own title. The examples come in English, Traditional Chinese, Simplified Chinese, Japanese and Korean; any other language gets the English ones.
- **Puts your wishes first**: tell your agent if you want a certain word, style or language in it.
- **Automatic, ask first or off**: a chuuni title for every new piece, only for those you say yes to, or for none. [Tell your agent](#using) which.
- **Stays on your computer**: it uses no network and no other package, and it never changes a project. Your agent writes the chuuni title into the project's `comment`.

## Quick start

1. Install [music-skill](https://github.com/owoevan-dev/music-skill) 0.18.0 or newer.
2. Tell your agent:

   > Install the music-skill plugin https://github.com/owoevan-dev/chuuni-titles at v1.0.0 and enable its code. From now on, use it to give every new piece a second title without asking me, and note that in my standing instructions so that it holds in later conversations too.

3. Ask for a piece as usual. When it delivers, your agent tells you both titles.

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow-dark.svg">
    <img src="docs/images/flow.svg" alt="Title, Draw, Write, Keep" width="830">
  </picture>
</p>

<details>
<summary><b>The command and what it prints</b></summary>

```text
python "<skill>/scripts/studio.py" run chuuni-titles title --title "The Shop After the Rain" --config ~/.music-skill/titles-enabled.json
```

```text
Write a second title for "The Shop After the Rain" in this chuuni tone (examples, draw 1 of 3)
  a Monday morning: Ashen Daybreak, Movement Zero
  the pudding at the back of the fridge: Awaken, Golden Fiend
  a lift that stops at the seventeenth floor: The Seventeenth Gate
  black coffee: Jet-Black Awakening
  nodding off in class: Abyssal Undertow
  a washing machine: White Vortex ~Weisser Mahlstrom~
```

Six rules follow. A title always gets the same six examples; `--draw 2` and `--draw 3` give the other twelve. `--language` says which language the title is in; without it, the title's letters decide.

</details>

## Make your own

To write a plugin that runs code, start from these files. The program is under a hundred lines of Python.

| File | What is in it |
|---|---|
| [music-skill-plugin.json](music-skill-plugin.json) | The manifest: the command and its options, the step of the workflow it helps, the hash of each installed file |
| [plugin_entry.py](plugin_entry.py) | The program: it reads the job, does one thing and leaves its result; when it can't, it says in one sentence what to do |
| [titles.json](titles.json) | The data: examples and rules in five languages. Replace them, and the titles take on another tone |
| [tests/test_titles.py](tests/test_titles.py) | The tests, which run without music-skill |
| [plugins.md](https://github.com/owoevan-dev/music-skill/blob/main/skills/music-production/references/plugins.md) | music-skill's guide to plugins |

After a change, write the hashes again and run the tests, in the plugin's folder (`<skill>` is the folder the music-production skill is installed in; see [Install by hand](#install)):

```text
python "<skill>/scripts/studio.py" plugin check . --write-files
python -m unittest discover -s tests
```

## More

<a id="install"></a>

<details>
<summary><b>Install by hand</b></summary>

`<skill>` is the folder the music-production skill is installed in, such as `$HOME/.claude/skills/music-production`, and `<config.json>` the configuration its setup wrote, such as `~/.music-skill/local-config.json`. The next line installs nothing yet: it shows what the plugin is and which files would be installed, and ends with instructions for installing exactly that commit. Follow them.

```text
python "<skill>/scripts/studio.py" plugin add https://github.com/owoevan-dev/chuuni-titles@v1.0.0 --config <config.json> --output ~/.music-skill/with-titles.json
```

Read its program, [plugin_entry.py](plugin_entry.py), and then enable it. `--code` lets it run with your rights, as with any plugin:

```text
python "<skill>/scripts/studio.py" plugin enable chuuni-titles --code --config ~/.music-skill/with-titles.json --output ~/.music-skill/titles-enabled.json
```

From then on use `~/.music-skill/titles-enabled.json`: give your agent its path (and update your standing instructions if they name the old one), or set `MUSIC_SKILL_CONFIG` to its absolute path.

</details>

<a id="using"></a>

<details>
<summary><b>Automatic, ask first, off</b></summary>

**Automatic.** This is what the sentence under [Quick start](#quick-start) asks for: your agent notes it in your standing instructions (`CLAUDE.md` or `AGENTS.md`). If you set the plugin up yourself, copy this into them:

```text
For every new piece made with music-skill, as long as the plugin chuuni-titles is enabled: once the title is settled, run
its command title without asking me, with that title as --title and the code of the language it is in as --language. Then
write the piece a second title in the same language, in the tone it shows. The piece keeps its own title. Put the second
one into song.project['comment'] in compose.py, before the save and after any comment that is there, and tell me both when
you deliver. Whatever I say about a single piece overrides this.
```

**Ask first.** Your agent also asks when your standing instructions say nothing of it. To switch to it, tell your agent:

> Ask me before you give a piece a chuuni title, and change the note in my standing instructions to say so.

**Off.** Tell your agent to turn it off. Or write a configuration without it, and use that one from then on:

```text
python "<skill>/scripts/studio.py" plugin disable chuuni-titles --config ~/.music-skill/titles-enabled.json --output ~/.music-skill/titles-off.json
```

</details>

<details>
<summary><b>Limits</b></summary>

- Whether a title is funny is up to the model your agent runs on. If you don't like one, ask for another.
- It does not look up whether somebody has used a title. Names like these are often taken, so look yours up before you publish a piece under it.
- Once enabled, its program runs with your rights and in no sandbox.

</details>

If an example turns out to belong to a work, or a line reads oddly, open an [issue](https://github.com/owoevan-dev/chuuni-titles/issues).

## Licence

[MIT](LICENSE). The logo's lettering is drawn from Noto Serif TC (SIL Open Font License).
