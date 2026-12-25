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
  <a href="README.ja.md">日本語</a> ·
  <strong>한국어</strong>
</p>

<p align="center">
  <a href="https://github.com/owoevan-dev/chuuni-titles/actions/workflows/tests.yml"><img src="https://github.com/owoevan-dev/chuuni-titles/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-111111" alt="Licence: MIT"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-111111" alt="Python 3.10 or newer">
  <a href="https://github.com/owoevan-dev/music-skill"><img src="https://img.shields.io/badge/music--skill-0.18%2B-111111" alt="music-skill 0.18 or newer"></a>
</p>

<p align="center"><strong>이것은 시연용 프로젝트입니다. 그대로 본보기로 삼을 수 있는, 작지만 온전한 music-skill 플러그인입니다.</strong></p>

하는 일은 간단합니다. [music-skill](https://github.com/owoevan-dev/music-skill/blob/main/README.ko.md)로 새로 만드는 곡마다 원래 제목과 별도로 일본 애니풍의 중2병 제목을 하나 더 붙입니다. 노래 제목처럼 짧고, 끝없이 거창하게. 원래 제목도 음악도 바뀌지 않습니다.

| 곡의 소재 | 중2병 제목 |
|---|---|
| 블랙커피 | 칠흑의 각성 |
| 회의실 에어컨 | 영구동토의 여제 |
| 전자레인지 | 금단의 60초 |
| 막차 | 종언의 강철 마수 |
| 냉장고 구석의 푸딩 | 깨어나라, 황금의 마신 |
| 17층에 멈춘 엘리베이터 | 제17의 문 |

플러그인에 들어 있는 예시 열여덟 개 가운데 여섯 개입니다. 예시는 분위기만 보여 줍니다. 당신의 곡에 붙일 제목은 에이전트가 그 곡에 맞춰 새로 씁니다.

## 할 수 있는 것

- **제목의 언어를 따르기**: 중2병 제목은 곡의 원래 제목과 같은 언어로 씁니다. 예시는 영어, 중국어 번체, 중국어 간체, 일본어, 한국어로 준비되어 있고, 다른 언어에서는 영어 예시가 나옵니다.
- **당신의 요청이 먼저**: 넣고 싶은 말이나 분위기, 언어가 있으면 에이전트에게 말하면 됩니다.
- **자동, 먼저 묻기, 끄기**: 새 곡마다 바로 붙이거나, 물어보고 붙이거나, 아예 붙이지 않거나. [에이전트에게 한마디만](#using) 하면 바뀝니다.
- **내 컴퓨터 안에서만 실행**: 네트워크를 쓰지 않고 다른 패키지도 필요 없으며, 프로젝트를 고치지 않습니다. 중2병 제목은 에이전트가 프로젝트의 `comment`에 덧붙입니다.

## 빠른 시작

1. 먼저 [music-skill](https://github.com/owoevan-dev/music-skill/blob/main/README.ko.md) 0.18.0 이상을 설치합니다.
2. 에이전트에게 이렇게 말하세요.

   > music-skill 플러그인 https://github.com/owoevan-dev/chuuni-titles 의 v1.0.0을 설치하고 코드 실행을 허용해 줘. 앞으로 새 곡을 만들 때마다 나한테 묻지 말고 이걸로 두 번째 제목을 붙여 줘. 다음 대화에서도 그렇게 하도록 내 고정 지침에도 적어 둬.

3. 평소처럼 곡을 부탁합니다. 곡을 전달할 때 에이전트가 두 제목을 모두 알려 줍니다.

## 작동 방식

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow.ko-dark.svg">
    <img src="docs/images/flow.ko.svg" alt="제목, 예시 뽑기, 쓰기, 곁에 두기" width="830">
  </picture>
</p>

<details>
<summary><b>명령과 출력되는 내용</b></summary>

```text
python "<skill>/scripts/studio.py" run chuuni-titles title --title "비 갠 뒤의 편의점" --config ~/.music-skill/titles-enabled.json
```

```text
"비 갠 뒤의 편의점"에 일본 애니풍 중2병 제목을 하나 더, 이런 분위기로 (예시 1/3)
  냉장고 구석의 푸딩: 깨어나라, 황금의 마신
  시험 전날 밤: 종말 전야
  회의실 에어컨: 영구동토의 여제
  월요일 아침: 잿빛 여명, 제0악장
  밤샘: 여명을 삼키는 자
  수업 시간에 꾸벅꾸벅 졸기: 심연인력(深淵引力)
```

그 뒤로 규칙 여섯 가지가 이어집니다. 같은 제목에는 언제나 같은 예시 여섯 개가 나오고, `--draw 2`와 `--draw 3`으로 나머지 열두 개를 볼 수 있습니다. `--language`는 제목이 어느 언어인지 알려 주며, 쓰지 않으면 제목의 글자를 보고 정합니다.

</details>

## 직접 만들기

코드를 실행하는 플러그인을 만들고 싶다면 다음 파일을 본보기로 삼으세요. 프로그램은 Python으로 백 줄도 되지 않습니다.

| 파일 | 내용 |
|---|---|
| [music-skill-plugin.json](music-skill-plugin.json) | 매니페스트: 명령과 그 옵션, 플러그인이 돕는 작업 단계, 설치되는 각 파일의 해시 |
| [plugin_entry.py](plugin_entry.py) | 프로그램: 작업 파일을 읽고, 한 가지 일만 하고, 결과를 남긴다. 할 수 없을 때는 무엇을 고치면 되는지 한 문장으로 알린다 |
| [titles.json](titles.json) | 데이터: 다섯 언어로 된 예시와 규칙. 바꿔 넣으면 다른 분위기가 된다 |
| [tests/test_titles.py](tests/test_titles.py) | 테스트: music-skill 없이도 실행된다 |
| [plugins.md](https://github.com/owoevan-dev/music-skill/blob/main/skills/music-production/references/plugins.md) | music-skill의 플러그인 가이드(영어) |

고친 뒤에는 플러그인 폴더에서 해시를 다시 적고 테스트를 실행합니다(`<skill>`은 music-skill의 스킬이 설치된 폴더입니다. [직접 설치하기](#install)를 보세요).

```text
python "<skill>/scripts/studio.py" plugin check . --write-files
python -m unittest discover -s tests
```

## 더 알아보기

<a id="install"></a>

<details>
<summary><b>직접 설치하기</b></summary>

`<skill>`은 music-skill의 스킬이 설치된 폴더로, 예를 들면 `$HOME/.claude/skills/music-production`입니다. `<config.json>`은 설치할 때 만들어진 설정 파일로, 예를 들면 `~/.music-skill/local-config.json`입니다. 다음 명령을 실행해도 아직 설치되지는 않습니다. 어떤 플러그인이고 어떤 파일이 설치되는지 보여 준 다음, 마지막에 해당 커밋을 그대로 설치하는 방법을 알려 주니 그대로 따라 하면 됩니다.

```text
python "<skill>/scripts/studio.py" plugin add https://github.com/owoevan-dev/chuuni-titles@v1.0.0 --config <config.json> --output ~/.music-skill/with-titles.json
```

프로그램([plugin_entry.py](plugin_entry.py))을 읽어 본 다음에 실행을 허용합니다. `--code`는 이 프로그램을 현재 사용자의 권한으로 실행하도록 허용하는 옵션입니다(다른 플러그인도 마찬가지입니다).

```text
python "<skill>/scripts/studio.py" plugin enable chuuni-titles --code --config ~/.music-skill/with-titles.json --output ~/.music-skill/titles-enabled.json
```

그다음부터는 `~/.music-skill/titles-enabled.json`을 씁니다. 에이전트에게 이 파일을 알려 주거나(고정 지침에 예전 설정 파일이 적혀 있으면 함께 고칩니다), `MUSIC_SKILL_CONFIG`에 그 절대 경로를 넣으세요.

</details>

<a id="using"></a>

<details>
<summary><b>자동, 먼저 묻기, 끄기</b></summary>

**자동**: [빠른 시작](#빠른-시작)에서 요청한 것이 바로 이 방식이며, 에이전트가 이 설정을 고정 지침(`CLAUDE.md` 또는 `AGENTS.md`)에 적어 둡니다. 직접 설치했다면 다음 글을 거기에 붙여 넣으세요.

```text
플러그인 chuuni-titles가 켜져 있으면, music-skill로 새 곡을 만들 때마다 제목이 정해지는 대로 나에게 묻지 말고 title 명령을 실행한다.
--title에는 그 제목을, --language에는 그 제목이 쓰인 언어의 코드(예: ko)를 넣는다. 거기 나온 분위기로 그 곡의 두 번째 제목을 같은 언어로
직접 쓴다. 원래 제목은 바꾸지 않는다. 두 번째 제목은 compose.py에서 저장하기 전에 song.project['comment']에, 이미 있는 comment
뒤에 이어 쓰고, 전달할 때 두 제목을 모두 알려 준다. 어떤 곡에 대해 내가 따로 말한 것이 있으면 그 곡에서는 그 말을 따른다.
```

**먼저 묻기**: 고정 지침에 아무 말이 없을 때도 에이전트가 먼저 묻습니다. 이쪽으로 바꾸려면 에이전트에게 이렇게 말하세요.

> 곡에 중2병 제목을 붙이기 전에 먼저 나에게 물어봐 줘. 내 고정 지침도 그렇게 고쳐 둬.

**끄기**: 에이전트에게 꺼 달라고 말하세요. 또는 이 플러그인을 끈 설정 파일을 새로 만들고, 그다음부터 그것을 씁니다.

```text
python "<skill>/scripts/studio.py" plugin disable chuuni-titles --config ~/.music-skill/titles-enabled.json --output ~/.music-skill/titles-off.json
```

</details>

<details>
<summary><b>한계</b></summary>

- 제목이 재미있는지는 에이전트가 쓰는 모델에 달려 있습니다. 마음에 들지 않으면 하나 더 써 달라고 하세요.
- 다른 사람이 이미 쓴 제목인지는 찾아보지 않습니다. 이런 제목은 자주 겹치니, 공개하기 전에 찾아보세요.
- 켜 두면 프로그램이 샌드박스 없이 현재 사용자의 권한으로 실행됩니다.

</details>

예시가 어떤 작품과 겹치거나 문장이 어색하면 [Issue](https://github.com/owoevan-dev/chuuni-titles/issues)로 알려 주세요.

## 라이선스

[MIT](LICENSE). 로고의 글자는 Noto Serif TC(SIL Open Font License)의 글자꼴로 그렸습니다.
