<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/logo-dark.svg">
    <img src="assets/brand/logo.svg" alt="chuuni-titles" width="440">
  </picture>
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <strong>日本語</strong> ·
  <a href="README.ko.md">한국어</a>
</p>

<p align="center">
  <a href="https://github.com/owoevan-dev/chuuni-titles/actions/workflows/tests.yml"><img src="https://github.com/owoevan-dev/chuuni-titles/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-111111" alt="Licence: MIT"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-111111" alt="Python 3.10 or newer">
  <a href="https://github.com/owoevan-dev/music-skill"><img src="https://img.shields.io/badge/music--skill-0.18%2B-111111" alt="music-skill 0.18 or newer"></a>
</p>

<p align="center"><strong>これはデモ用のプロジェクトです。そのまま手本にできる、小さくて完結した music-skill プラグインです。</strong></p>

することは単純です。[music-skill](https://github.com/owoevan-dev/music-skill/blob/main/README.ja.md) で新しく作る曲ごとに、本来の題名とは別に、中二病全開の題名をもうひとつ付けます。曲の題名らしく短く、とことん大げさに。本来の題名も音楽も変わりません。

| 曲の題材 | 中二な題名 |
|---|---|
| ブラックコーヒー | 漆黒の覚醒 |
| 会議室の冷房 | 永久凍土の女帝 |
| 電子レンジ | 禁断の六十秒 |
| 終電 | 終焉ノ鋼獣 |
| 冷蔵庫の奥のプリン | 目覚めよ、黄金の魔神 |
| 十七階に着いたエレベーター | 第十七の門 |

プラグインに入っている十八の例のうちの六つです。どれも雰囲気を伝えるための例で、あなたの曲の題名は、エージェントがその曲のために新しく考えます。

## できること

- **題名の言語に合わせる**：中二な題名は、曲の本来の題名と同じ言語で付けます。例は英語、繁体字中国語、簡体字中国語、日本語、韓国語の五つの言語で用意してあり、ほかの言語では英語の例になります。
- **あなたの希望が優先**：入れたい言葉や作風、使いたい言語があれば、エージェントに伝えてください。
- **自動、先にたずねる、止める**：毎回付けるか、たずねて同意を得たときだけ付けるか、まったく付けないか。[エージェントにひとこと](#using)言えば切り替わります。
- **自分のパソコンの中だけで動く**：通信はせず、ほかのパッケージも要りません。プロジェクトを書き換えることもありません。中二な題名は、エージェントがプロジェクトの `comment` に書き足します。

## クイックスタート

1. 先に [music-skill](https://github.com/owoevan-dev/music-skill/blob/main/README.ja.md) 0.18.0 以降を入れます。
2. エージェントにこう頼みます。

   > music-skill のプラグイン https://github.com/owoevan-dev/chuuni-titles の v1.0.0 をインストールして、コードを有効にして。これからは新しい曲を作るたびに、私に確認せず、これでふたつ目の題名を付けて。次からの会話でもそうするように、私の永続的な指示にも書いておいて。

3. いつものように曲を頼みます。納品のときに、エージェントが両方の題名を伝えます。

## しくみ

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow.ja-dark.svg">
    <img src="docs/images/flow.ja.svg" alt="題名、例を選ぶ、書く、添える" width="830">
  </picture>
</p>

<details>
<summary><b>コマンドとその出力</b></summary>

```text
python "<skill>/scripts/studio.py" run chuuni-titles title --title "雨上がりのコンビニ" --config ~/.music-skill/titles-enabled.json
```

```text
「雨上がりのコンビニ」に、この調子で中二な題名をもうひとつ（作例 1/3）
  床屋の鋏：断罪の双刃
  消えたリモコン：虚空パラドックス
  信号機：翠と緋の協奏曲（コンチェルト）
  徹夜：暁を喰らう者
  授業中の眠気：深淵ノ引力
  冷蔵庫の奥のプリン：目覚めよ、黄金の魔神
```

このあとに六つの決まりが続きます。同じ題名には、いつも同じ六つの例が出ます。`--draw 2` と `--draw 3` で、残りの十二の例が見られます。`--language` は題名の言語を伝えるもので、省くと題名の文字から判断します。

</details>

## 自分で作る

コードを実行するプラグインを書くなら、次のファイルを手本にしてください。プログラムは Python で百行足らずです。

| ファイル | 中身 |
|---|---|
| [music-skill-plugin.json](music-skill-plugin.json) | マニフェスト：コマンドとそのオプション、作業のどの段階を助けるか、インストールされる各ファイルのハッシュ |
| [plugin_entry.py](plugin_entry.py) | プログラム：ジョブを読み、ひとつのことをし、結果を残す。できないときは、どう直せばよいかを一文で伝える |
| [titles.json](titles.json) | データ：五つの言語の例と決まり。差し替えれば、別の語り口になる |
| [tests/test_titles.py](tests/test_titles.py) | テスト：music-skill がなくても動く |
| [plugins.md](https://github.com/owoevan-dev/music-skill/blob/main/skills/music-production/references/plugins.md) | music-skill のプラグインガイド（英語） |

変更したら、プラグインのフォルダーでハッシュを書き直し、テストを実行します（`<skill>` は music-skill のスキルを入れたフォルダーです。[自分でインストールする](#install)を参照）。

```text
python "<skill>/scripts/studio.py" plugin check . --write-files
python -m unittest discover -s tests
```

## 詳しく

<a id="install"></a>

<details>
<summary><b>自分でインストールする</b></summary>

`<skill>` は music-skill のスキルを入れたフォルダー、たとえば `$HOME/.claude/skills/music-production` です。`<config.json>` は music-skill のセットアップで作られた設定ファイル、たとえば `~/.music-skill/local-config.json` です。次の行ではまだインストールされません。どんなプラグインで何が入るのかを表示し、最後に、そのコミットだけを入れる方法を示すので、それに従ってください。

```text
python "<skill>/scripts/studio.py" plugin add https://github.com/owoevan-dev/chuuni-titles@v1.0.0 --config <config.json> --output ~/.music-skill/with-titles.json
```

プログラムの中身（[plugin_entry.py](plugin_entry.py)）を読んでから、有効にします。`--code` は、このプログラムをあなたの権限で実行することを許可します（どのプラグインでも同じです）。

```text
python "<skill>/scripts/studio.py" plugin enable chuuni-titles --code --config ~/.music-skill/with-titles.json --output ~/.music-skill/titles-enabled.json
```

以後は `~/.music-skill/titles-enabled.json` を使います。エージェントにこのファイルのパスを伝えるか（永続的な指示に前の設定ファイルが書いてあれば、そこも直します）、`MUSIC_SKILL_CONFIG` にその絶対パスを設定してください。

</details>

<a id="using"></a>

<details>
<summary><b>自動、先にたずねる、止める</b></summary>

**自動**：[クイックスタート](#クイックスタート)の文面で頼むと、こうなります。エージェントが、あなたの永続的な指示（`CLAUDE.md` か `AGENTS.md`）に書き留めます。自分でインストールしたときは、次の文をそこに貼ってください。

```text
music-skill で新しく曲を作るたびに、プラグイン chuuni-titles が有効になっているかぎり：題名が決まったら、私に確認せずに title コマンドを
実行する。--title にはその題名、--language にはその題名の言語のコード（例：ja）を渡す。示された調子で、その曲のふたつ目の題名を同じ言語で
考える。本来の題名は変えない。ふたつ目は compose.py で保存の前に song.project['comment'] に書き、すでにある comment の後に続ける。
納品のときに両方の題名を伝える。ある曲について私が別のことを言ったら、その曲ではそちらに従う。
```

**先にたずねる**：永続的な指示にこの件について何も書いていないときも、エージェントは先にたずねます。切り替えるには、エージェントにこう頼みます。

> 曲に中二な題名を付ける前に、私に確認して。永続的な指示もそのように書き換えて。

**止める**：止めてほしいとエージェントに伝えます。または、無効にした設定ファイルを書き出し、以後はそちらを使います。

```text
python "<skill>/scripts/studio.py" plugin disable chuuni-titles --config ~/.music-skill/titles-enabled.json --output ~/.music-skill/titles-off.json
```

</details>

<details>
<summary><b>できないこと</b></summary>

- 題名がおもしろいかどうかは、エージェントのモデルしだいです。気に入らなければ、もうひとつ頼んでください。
- ほかの誰かが使っている題名かどうかは調べません。こうした題名はすでに使われていることも多いので、公開する前に調べてください。
- 有効にすると、プログラムはあなたの権限で動き、サンドボックスはありません。

</details>

例がどこかの作品と重なっていたり、文が不自然だったりしたら、[Issue](https://github.com/owoevan-dev/chuuni-titles/issues) で知らせてください。

## ライセンス

[MIT](LICENSE)。ロゴの文字は Noto Serif TC（SIL Open Font License）の字形から描いています。
