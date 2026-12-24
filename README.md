# chuuni-titles

[繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

A [music-skill](https://github.com/owoevan-dev/music-skill) plugin that gives every new piece a second title beside its own: as short as a song's name, and as wildly dramatic as Japanese *chuuni* gets.

| The piece | Its second title |
| --- | --- |
| The Shop After the Rain | Sleepless Citadel, Inverted |
| The Cat's Afternoon Nap | Armistice of the Amber Tyrant |
| Laundry Day | Triumph of a Thousand Banners |

*Chuuni* is short for the Japanese *chūnibyō*, "eighth-grader syndrome". Picture a kid who swears that a secret power lies sealed within, and turn everyday things into myth with that same straight face. In a puddle, a shop becomes a sleepless citadel hanging upside down. A cat's nap is a truce signed by the amber-eyed tyrant. From the washing line, a thousand banners fly in triumph.

It is a joke, and silly on purpose. It is also a whole music-skill plugin that runs code, its program under a hundred lines of Python, to read when you want to write your own.

## What it does

Its one command shows the tone: six examples, drawn for the title of a piece, and six rules for writing such a title. It makes none itself, and there is no pattern to fill in: your agent (or you) reads it and writes one for that piece alone.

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

The six rules follow. All of it is kept in `titles.txt`, in the folder the run makes.

- **The piece keeps its own title.** Whoever writes the second one adds it to the project's `comment`, which nothing plays, so the music does not change. The plugin itself changes no project.
- **In your language, whichever it is.** The second title is written in the language you speak with your agent, whatever language the piece's own title is in. Your agent tells the command which (`--language ko`).
- **Your wishes go first.** Tell your agent if you want a certain word, style or language in it.
- A title always gets the same six examples. `--draw 2` and `--draw 3` give the other twelve.
- The examples come in English, Traditional Chinese, Simplified Chinese, Japanese and Korean, whichever your agent names. For any other language they are in English: they are there for the tone, and that carries over. If no language is named, the title's letters decide: Japanese for a title with kana in it, Korean for one with Hangul, Traditional Chinese for one with Chinese characters and neither of those, English for the rest.
- It uses no network and no other package, and writes only into the folder of its run.

## Install it

It needs music-skill 0.18.0 or newer (0.17 refuses it with an error about `provides.commands.title`). Tell your agent:

> Install the music-skill plugin https://github.com/owoevan-dev/chuuni-titles at v1.0.0 and enable its code. From now on, give every new piece a second title with it without asking me, and note that in my standing instructions so that it holds in later conversations too.

That is all: from then on your agent gives every new piece one without being asked. To be asked first, or to turn it off, see the [three ways to use it](#three-ways-to-use-it).

Or do it yourself. `<skill>` is the folder music-skill's skill is installed in, such as `$HOME/.claude/skills/music-production` (PowerShell and bash both know `$HOME`), and `<config.json>` the configuration its setup wrote, such as `~/.music-skill/local-config.json`. The next line installs nothing yet. It shows what the plugin is and which files would be installed, and ends with the way to install exactly that commit: usually one more line, which you then run.

```text
python "<skill>/scripts/studio.py" plugin add https://github.com/owoevan-dev/chuuni-titles@v1.0.0 --config <config.json> --output ~/.music-skill/with-titles.json
```

Once it is installed, read its program, [plugin_entry.py](plugin_entry.py), and then enable it. `--code` lets it run with your rights, as any plugin's would:

```text
python "<skill>/scripts/studio.py" plugin enable chuuni-titles --code --config ~/.music-skill/with-titles.json --output ~/.music-skill/titles-enabled.json
```

From then on use `~/.music-skill/titles-enabled.json`: name it to your agent, or set `MUSIC_SKILL_CONFIG` to its absolute path. The configuration you started from is not changed.

## Three ways to use it

**Automatic.** Every new piece gets its second title once its own is settled, with no question. This is what the sentence above asks for: your agent notes it in your standing instructions (`CLAUDE.md` or `AGENTS.md`). If you set the plugin up yourself, copy this into them:

```text
For every new piece made with music-skill, as long as the plugin chuuni-titles is enabled: once the title is settled, run
its command title without asking me, with that title as --title and the code of the language I speak as --language. Then
write the piece a second title in my language, in the tone it shows. The piece keeps its own title. Put the second one
into song.project['comment'] in compose.py, before the save and after any comment that is there, and tell me both when you
deliver.
```

**Asked first.** Your agent offers it for each piece and goes on only if you say yes. This is also how it works when your standing instructions say nothing of it. To switch to it, tell your agent:

> Ask me before you give a piece a chuuni title, and change the note in my standing instructions to say so.

**Off.** Tell your agent to turn it off. Or write a configuration without it, and use that one from then on:

```text
python "<skill>/scripts/studio.py" plugin disable chuuni-titles --config ~/.music-skill/titles-enabled.json --output ~/.music-skill/titles-off.json
```

It stays installed: go back to `titles-enabled.json` and it is on again.

A piece you already have can get one too: ask for a chuuni title. To write it yourself, run the command under [What it does](#what-it-does) for the examples and the rules, and add your title after what is in the project's `comment`.

## Read it as an example

| File | What it shows |
| --- | --- |
| [music-skill-plugin.json](music-skill-plugin.json) | the manifest: a command, its options, the step of the workflow it helps, what the plugin needs, the hash of each installed file |
| [plugin_entry.py](plugin_entry.py) | reading the job, doing one thing, refusing in a sentence the user can act on, leaving `result.json` |
| [titles.json](titles.json) | data beside the code: the headings, examples and rules, in five languages |
| [tests/test_titles.py](tests/test_titles.py) | an installed copy run as music-skill runs it, without music-skill |
| [.gitattributes](.gitattributes) | LF line endings on every system, so that the hashes hold on Windows too |

music-skill's guide describes the interface: [Plugins](https://github.com/owoevan-dev/music-skill/blob/main/skills/music-production/references/plugins.md). After a change, in the folder of your copy of this repository (the installed one has no tests):

```text
python "<skill>/scripts/studio.py" plugin check . --write-files
python -m unittest discover -s tests
```

The first writes the hashes of the installed files into the manifest again. A changed plugin gets a new version.

## The examples

There are eighteen, written for this plugin. They borrow the tone of the genre, and none was taken on purpose from a work's title, characters or moves; if one turns out to belong to a work people know, open an issue and it goes. Names this short and this grand do get used more than once, though: a few of these are also the name of a track, a game or a weapon somewhere, so look yours up before you publish a piece under it. How grand is grand enough is a matter of taste, here the author's.

## Licence

[MIT](LICENSE)
