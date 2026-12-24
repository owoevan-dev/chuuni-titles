"""chuuni-titles: the tone of a short, wildly dramatic title, shown for a piece that is to get a second one beside its own.

A whole plugin of music-skill that runs code, short enough to read in one sitting.  music-skill starts it as
`python -B plugin_entry.py <job.json>` (references/plugins.md, "Plugins that run code"): it reads its options from the
job, writes what it has to give into the job's output folder, and leaves result.json there.  It changes no project and
makes no title: whoever ran it writes one for that piece, in the tone of the examples and the user's own language.
"""

import hashlib
import json
from pathlib import Path
import sys
import unicodedata

HERE = Path(__file__).resolve().parent  # the installed copy, not the folder it was written in
SHOWN = 6  # examples in one draw, a third of those in titles.json


class Refused(Exception):
    """What the user has to change, in one sentence: it becomes the message of a failed result."""


def page_language(said, title, pages):
    """The language of the page to show.  Where the user's is said: that one, or en if no page is in it; of the two
    Chinese ones zh-CN where the code says so, else zh-TW.  Else by the title's letters: ja with a kana letter in it, ko
    with a Korean one, zh-TW with a Chinese character, en for any other.  (Unicode names the marks that stand among the
    kana, the middle dot and the long mark, apart from the letters: a Chinese title may hold them.)"""
    code, *region = said.strip().lower().replace('_', '-').split('-')  # ja of ja-JP
    if code == 'zh':
        return 'zh-CN' if {'cn', 'sg', 'hans'} & set(region) and 'hant' not in region else 'zh-TW'
    if code:
        return code if code in pages else 'en'
    names = '|'.join(unicodedata.name(character, '') for character in title)
    for letter, language in (('HIRAGANA LETTER', 'ja'), ('KATAKANA LETTER', 'ja'), ('HANGUL', 'ko'), ('CJK ', 'zh-TW')):
        if letter in names:
            return language
    return 'en'


def drawn(examples, title, draw):
    """The examples of draw 1, 2, 3 and so on for a title: all of them in an order that the title alone decides, six at
    a time, from the first again after the last.  A title always gets the same ones, on every computer."""
    order = sorted(examples, key=lambda e: hashlib.sha256(f'{title}|{e["id"]}'.encode('utf-8')).hexdigest())
    first = SHOWN * (draw - 1) % len(order)
    return order[first : first + SHOWN]


def tone(options):
    """The text to show for the options the user gave, and the line that sums it up."""
    title = options.get('--title', '').strip()
    if not title:
        raise Refused('give the title of the piece: --title "<title>"')
    data = json.loads((HERE / 'titles.json').read_text(encoding='utf-8'))
    language = page_language(options.get('--language', ''), title, data['languages'])
    draw = options.get('--draw', 1)  # a number comes as 2.0, and 2.5 is a number too
    if draw < 1 or draw != int(draw):
        raise Refused(f'--draw is a whole number from 1, not {draw!r}')
    words, draws = data['languages'][language], len(data['examples']) // SHOWN
    lines = [words['heading'].format(title=title, draw=(int(draw) - 1) % draws + 1, draws=draws)]
    lines += ['  ' + words['example'].format(**one[language]) for one in drawn(data['examples'], title, int(draw))]
    lines += [f'- {rule}' for rule in words['rules']]
    return '\n'.join(lines) + '\n', 'write the second title yourself, in this tone; the piece keeps its own'


def main(job_file):
    job = json.loads(Path(job_file).read_text(encoding='utf-8'))
    output = Path(job['output'])
    try:
        text, message = tone(dict(job['values']))  # [[name, value], ...]; one given twice counts as given last
        (output / 'titles.txt').write_text(text, encoding='utf-8', newline='\n')
        print(text, end='')  # shown on the terminal as it comes, each line marked with the plugin's name
        result = {'result': 1, 'status': 'ok', 'files': ['titles.txt'], 'message': message}
    except Refused as error:
        result = {'result': 1, 'status': 'failed', 'message': str(error)}
    (output / 'result.json').write_text(json.dumps(result, ensure_ascii=False), encoding='utf-8')
    return 0 if result['status'] == 'ok' else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
