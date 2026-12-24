# chuuni-titles

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

[music-skill](https://github.com/owoevan-dev/music-skill) 플러그인입니다. 새로 만드는 곡마다 원래 제목과 별도로 일본 애니풍의 중2병 제목을 하나 더 붙입니다. 노래 제목처럼 짧고, 끝없이 거창하게.

| 곡 | 두 번째 제목 |
| --- | --- |
| 비 갠 뒤의 편의점 | 거꾸로 선 불야성 |
| 고양이의 낮잠 | 호박빛 폭군의 휴전 협정 |
| 빨래하는 날 | 천 개의 깃발, 개선가 |

'chuuni'는 중2병을 뜻하는 일본어 'chūnibyō'를 줄인 말입니다. 자기 안에 비밀의 힘이 봉인되어 있다고 철석같이 믿는 아이를 떠올려 보세요. 그 진지한 얼굴 그대로, 일상을 신화로 바꾸는 겁니다. 물웅덩이에 비친 편의점은 거꾸로 선 불야성이고, 호박색 눈을 감는 고양이는 휴전 협정에 서명한 폭군이며, 베란다에 널린 빨래는 승리를 알리며 나부끼는 천 개의 깃발입니다.

일부러 유치하게 만든 장난입니다. 동시에, 코드를 실행하는 music-skill 플러그인의 예제이기도 합니다. 프로그램이 Python으로 백 줄도 안 되니, 직접 플러그인을 만들 때 읽어 보세요.

## 하는 일

명령은 하나뿐이고, 하는 일은 이 분위기를 보여 주는 것입니다. 곡 제목에 따라 예시 여섯 개를 뽑고, 이어서 제목을 짓는 규칙 여섯 가지를 보여 줍니다. 제목을 직접 만들어 내지는 않으며, 빈칸을 채우는 틀도 없습니다. 에이전트(또는 당신)가 읽고 그 곡만의 제목을 씁니다.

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

이어서 규칙 여섯 가지가 나옵니다. 표시된 내용은 모두 실행할 때마다 만들어지는 폴더의 `titles.txt`에 남습니다.

- **곡의 원래 제목은 그대로입니다.** 두 번째 제목은 쓴 사람이 프로젝트의 `comment`에 덧붙입니다. 연주에 쓰이지 않는 항목이라 음악은 바뀌지 않습니다. 플러그인 자체는 어떤 프로젝트도 고치지 않습니다.
- **당신의 언어로 씁니다.** 곡의 원래 제목이 어느 언어이든, 두 번째 제목은 당신이 에이전트와 이야기하는 언어로 씁니다. 어느 언어인지는 에이전트가 명령을 실행할 때 지정합니다(예: `--language ko`).
- **당신의 요청이 먼저입니다.** 넣고 싶은 말이나 분위기, 언어가 있으면 에이전트에게 말하면 됩니다.
- 같은 제목이면 늘 같은 예시 여섯 개가 나옵니다. `--draw 2`와 `--draw 3`을 쓰면 나머지 열두 개를 볼 수 있습니다.
- 예시는 영어, 중국어 번체, 중국어 간체, 일본어, 한국어로 준비되어 있으며, 에이전트가 지정한 언어로 나옵니다. 다른 언어에서는 영어 예시가 나옵니다. 예시는 분위기를 보여 주기 위한 것이고, 분위기는 어느 언어로도 통합니다. 언어를 지정하지 않으면 제목의 글자로 정합니다. 가나가 있으면 일본어, 한글이 있으면 한국어, 둘 다 없고 한자가 있으면 중국어 번체, 나머지는 영어입니다.
- 네트워크를 쓰지 않고 다른 패키지도 필요 없으며, 실행할 때 만들어진 폴더에만 파일을 씁니다.

## 설치

music-skill 0.18.0 이상이 필요합니다(0.17에서는 `provides.commands.title` 관련 오류가 나면서 설치되지 않습니다). 에이전트에게 이렇게 말하세요.

> music-skill 플러그인 https://github.com/owoevan-dev/chuuni-titles 의 v1.0.0을 설치하고 코드 실행을 허용해 줘. 앞으로 새 곡을 만들 때마다 나한테 묻지 말고 이걸로 두 번째 제목을 붙여 줘. 다음 대화에서도 그렇게 하도록 내 고정 지침에도 적어 둬.

이것으로 끝입니다. 그 뒤로는 에이전트가 새 곡마다 두 번째 제목을 알아서 붙입니다. 매번 먼저 물어보게 하거나 끄고 싶다면 [세 가지 사용법](#세-가지-사용법)을 보세요.

직접 할 수도 있습니다. `<skill>`은 music-skill의 스킬이 설치된 폴더로, 예를 들면 `$HOME/.claude/skills/music-production`입니다(`$HOME`은 PowerShell과 bash에서 모두 통합니다). `<config.json>`은 설치할 때 만들어진 설정 파일로, 예를 들면 `~/.music-skill/local-config.json`입니다. 다음 명령을 실행해도 아직 설치되지는 않습니다. 어떤 플러그인이고 어떤 파일이 설치되는지 보여 준 다음, 마지막에 해당 커밋을 그대로 설치하는 방법을 알려 줍니다. 대개 명령 한 줄이니 이어서 실행하면 됩니다.

```text
python "<skill>/scripts/studio.py" plugin add https://github.com/owoevan-dev/chuuni-titles@v1.0.0 --config <config.json> --output ~/.music-skill/with-titles.json
```

설치가 끝나면 먼저 프로그램([plugin_entry.py](plugin_entry.py))을 읽어 보고, 그다음에 실행을 허용합니다. `--code`는 이 프로그램을 현재 사용자의 권한으로 실행하도록 허용하는 옵션입니다(다른 플러그인도 마찬가지입니다).

```text
python "<skill>/scripts/studio.py" plugin enable chuuni-titles --code --config ~/.music-skill/with-titles.json --output ~/.music-skill/titles-enabled.json
```

그다음부터는 `~/.music-skill/titles-enabled.json`을 씁니다. 에이전트에게 이 파일을 알려 주거나, `MUSIC_SKILL_CONFIG`에 그 절대 경로를 넣으세요. 원래 설정 파일은 바뀌지 않습니다.

## 세 가지 사용법

**자동**: 새 곡의 제목이 정해지면 묻지 않고 바로 하나를 더 붙입니다. 위의 부탁이 바로 이 방식이며, 에이전트가 당신의 고정 지침(`CLAUDE.md` 또는 `AGENTS.md`)에 적어 둡니다. 직접 설치했다면 다음 글을 거기에 붙여 넣으세요.

```text
플러그인 chuuni-titles가 켜져 있으면, music-skill로 새 곡을 만들 때마다 제목이 정해지는 대로 나에게 묻지 말고 title 명령을 실행한다.
--title에는 그 제목을, --language에는 내가 쓰는 언어의 코드(예: ko)를 넣는다. 거기 나온 분위기로 그 곡의 두 번째 제목을 내 언어로
직접 쓴다. 원래 제목은 바꾸지 않는다. 두 번째 제목은 compose.py에서 저장하기 전에 song.project['comment']에, 이미 있는 comment
뒤에 이어 쓰고, 전달할 때 두 제목을 모두 알려 준다.
```

**먼저 묻기**: 곡마다 에이전트가 먼저 묻고, 동의할 때만 붙입니다. 고정 지침에 아무 말이 없을 때도 이렇게 됩니다. 이쪽으로 바꾸려면 에이전트에게 이렇게 말하세요.

> 곡에 중2병 제목을 붙이기 전에 먼저 나에게 물어봐 줘. 내 고정 지침도 그렇게 고쳐 둬.

**끄기**: 에이전트에게 꺼 달라고 말하세요. 또는 이 플러그인을 끈 설정 파일을 새로 만들고, 그다음부터 그것을 씁니다.

```text
python "<skill>/scripts/studio.py" plugin disable chuuni-titles --config ~/.music-skill/titles-enabled.json --output ~/.music-skill/titles-off.json
```

설치된 채로 남아 있으니, `titles-enabled.json`으로 돌아가면 다시 켜집니다.

이미 있는 곡에도 붙일 수 있습니다. 중2병 제목을 하나 달라고 하면 됩니다. 직접 짓고 싶다면 [하는 일](#하는-일)의 명령으로 예시와 규칙을 보고, 지은 제목을 프로젝트의 `comment`에 이미 있는 내용 뒤에 덧붙이세요.

## 예시로 읽기

| 파일 | 볼 것 |
| --- | --- |
| [music-skill-plugin.json](music-skill-plugin.json) | 매니페스트: 명령 하나와 그 옵션, 플러그인이 돕는 작업 단계, 플러그인 실행에 필요한 것, 설치되는 각 파일의 해시 |
| [plugin_entry.py](plugin_entry.py) | 작업 파일을 읽고, 한 가지 일만 하고, 할 수 없을 때는 무엇을 고치면 되는지 한 문장으로 알리고, `result.json`을 남긴다 |
| [titles.json](titles.json) | 코드 옆에 둔 데이터: 다섯 언어의 머리말과 예시, 제목 짓는 규칙 |
| [tests/test_titles.py](tests/test_titles.py) | 설치된 상태의 사본을, music-skill 없이 music-skill과 같은 방식으로 실행하는 테스트 |
| [.gitattributes](.gitattributes) | 어느 시스템에서나 줄 끝은 LF. Windows에서도 해시가 맞도록 |

인터페이스는 music-skill의 가이드에 설명되어 있습니다: [Plugins](https://github.com/owoevan-dev/music-skill/blob/main/skills/music-production/references/plugins.md)(영어). 고친 뒤에는 이 저장소를 복제한 로컬 폴더에서 다음을 실행합니다(설치된 사본에는 테스트가 없습니다).

```text
python "<skill>/scripts/studio.py" plugin check . --write-files
python -m unittest discover -s tests
```

첫 줄은 설치되는 파일의 해시를 매니페스트에 다시 적습니다. 고친 플러그인에는 새 버전 번호를 붙입니다.

## 예시에 대하여

모두 열여덟 개이며, 전부 이 플러그인을 위해 쓴 것입니다. 이 장르 특유의 문체만 빌렸고, 어떤 작품의 제목이나 등장인물, 기술 이름을 일부러 가져온 것은 없습니다. 혹시 잘 알려진 작품에 나오는 것이 있다면 issue를 열어 주세요. 빼겠습니다. 다만 이렇게 짧고 거창한 이름은 이미 누군가 썼을 수 있습니다. 여기에도 어떤 곡이나 게임, 무기의 이름과 같은 것이 몇 개 있으니, 곡을 공개하기 전에 쓸 제목을 한번 검색해 보세요. 어느 정도로 거창해야 적당한지는 취향의 문제이고, 여기 제목들은 만든 사람의 취향을 따랐습니다.

## 라이선스

[MIT](LICENSE)
