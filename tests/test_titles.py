"""The plugin run as music-skill runs it: python -m unittest discover -s tests"""

import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / 'music-skill-plugin.json').read_text(encoding='utf-8'))
TITLE = MANIFEST['provides']['commands']['title']
DATA = json.loads((ROOT / 'titles.json').read_text(encoding='utf-8'))
EXAMPLES = {e['id']: e for e in DATA['examples']}
READMES = {language: 'README.md' if language == 'en' else f'README.{language}.md' for language in DATA['languages']}
# of a Windows terminal in that language; the Traditional Chinese page also shows where the title's letters chose it
CODE_PAGES = {'en': ['ascii'], 'zh-TW': ['cp950', 'cp936'], 'zh-CN': ['cp936'], 'ja': ['cp932'], 'ko': ['cp949']}
# as music-skill starts a plugin's program: without the folders this Python was told of, where a file could lie that the
# manifest does not name, and with UTF-8 for what it prints
ENVIRONMENT = {k: v for k, v in os.environ.items() if k not in ('PYTHONPATH', 'PYTHONSTARTUP', 'PYTHONHOME')}
ENVIRONMENT |= {'PYTHONDONTWRITEBYTECODE': '1', 'PYTHONUNBUFFERED': '1', 'PYTHONIOENCODING': 'utf-8'}


def short(title, language):
    """Whether a title is as short as the second rule asks, a reading in another tongue behind it not counted."""
    title = re.sub(r'《.+》|（.+）|\(.+\)|~.+~', '', title)
    if language in ('en', 'ko'):
        return len(title.split()) <= {'en': 5, 'ko': 4}[language]
    return len(title) <= 10


def words(title, language):
    """What a title is made of: an English one's words, another's pairs of neighbouring characters, little words left out."""
    if language == 'en':
        return set(re.findall(r'\w+', title.lower())) - {'a', 'and', 'of', 'the'}
    return {title[i : i + 2] for i in range(len(title) - 1) if not set(title[i : i + 2]) & set('的與与のノと의와 ')}


class Titles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """An installed copy to run: the manifest and the files it names, nothing else of this repository."""
        folder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        cls.installed = Path(folder.name)
        for name in ('music-skill-plugin.json', *MANIFEST['files']):
            shutil.copyfile(ROOT / name, cls.installed / name)

    def run_title(self, *words):
        """(exit code, result.json, titles.txt or None, what it printed) of `title` run with these words after it, on a
        job as the skill writes it: each option's value in the type the manifest gives the option."""
        kinds = {a['name']: {'text': str, 'number': float}[a['type']] for a in TITLE['args']}
        values = [[name, kinds[name](word)] for name, word in zip(words[::2], words[1::2])]
        with tempfile.TemporaryDirectory() as folder:
            job = {
                'job': 1,
                'plugin': f'{MANIFEST["name"]}@{MANIFEST["version"]}',
                'command': 'title',
                'args': list(words),
                'values': values,
                'project': None,
                'render': None,
                'output': folder,
                'ffmpeg': None,
                'python': sys.executable,
            }
            (Path(folder) / 'job.json').write_text(json.dumps(job), encoding='utf-8')
            done = subprocess.run(
                [sys.executable, '-B', str(self.installed / MANIFEST['entry']), str(Path(folder) / 'job.json')],
                cwd=self.installed,
                env=ENVIRONMENT,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                encoding='utf-8',
                timeout=60,
            )
            files = {p.name: p.read_text(encoding='utf-8') for p in Path(folder).iterdir() if p.name != 'job.json'}
        self.assertIn('result.json', files, done.stdout)
        result = json.loads(files['result.json'])
        self.assertIs(type(result['result']), int)  # True and 1.0 are equal to 1, and the skill refuses both
        self.assertIsInstance(result.get('message', ''), str)
        self.assertEqual(result.get('files', []), [name for name in files if name != 'result.json'])
        self.assertLessEqual(set(files), {'result.json', 'titles.txt'})
        self.assertEqual({p.name for p in self.installed.iterdir()}, {'music-skill-plugin.json', *MANIFEST['files']})
        return done.returncode, result, files.get('titles.txt'), done.stdout

    def six(self, language, *words):
        """The ids of the six examples a run shows, in its order, each written as that language writes one."""
        code, result, text, printed = self.run_title(*words)
        self.assertEqual((code, result['result'], result['status']), (0, 1, 'ok'), printed)
        self.assertEqual(printed, text)
        given, said, lines = dict(zip(words[::2], words[1::2])), DATA['languages'][language], text.splitlines()
        draw = (int(given.get('--draw', 1)) - 1) % 3 + 1
        self.assertEqual(lines[0], said['heading'].format(title=given['--title'].strip(), draw=draw, draws=3))
        self.assertEqual(lines[7:], [f'- {rule}' for rule in said['rules']])
        written = {'  ' + said['example'].format(**e[language]): name for name, e in EXAMPLES.items()}
        self.assertLessEqual(set(lines[1:7]), set(written))
        return [written[line] for line in lines[1:7]]

    def test_a_title_always_gets_the_same_six(self):
        # by name: these, in this order, on every system
        six = ['movement-zero', 'awaken', 'numbered-gate', 'jet-black', 'abyss', 'two-tongues']
        self.assertEqual(self.six('en', '--title', 'The Shop After the Rain'), six)
        self.assertEqual(self.six('en', '--title', '  The Shop After the Rain '), six)
        self.assertNotEqual(self.six('en', '--title', 'The Shop After the Snow'), six)

    def test_every_example_comes_up_once_before_one_comes_again(self):
        draws = [self.six('en', '--title', 'Nap', '--draw', str(n)) for n in range(1, 5)]
        self.assertEqual(len({name for six in draws[:3] for name in six}), 18)
        self.assertEqual(draws[3], draws[0])
        twice = self.six('en', '--title', 'Nap', '--draw', '2', '--draw', '3')
        self.assertEqual(twice, draws[2], 'an option given twice counts as given last')

    def test_the_page_is_in_the_language_said_or_else_goes_by_the_title(self):
        for title, language in {
            '雨後的便利商店': 'zh-TW',
            '雨‧風': 'zh-TW',
            '雨・風': 'zh-TW',  # the katakana middle dot is no letter
            '雨ー': 'zh-TW',  # nor are the long marks
            '雨ｰ': 'zh-TW',
            '雨后的便利店': 'zh-TW',  # what is written alike in both is not told apart: the option says which
            '비 갠 뒤의 편의점': 'ko',
            '雨 뒤의 편의점': 'ko',
            'Rain 비': 'ko',
            'ㅋㅋ': 'ko',
            '雨上がり': 'ja',
            '비と雨': 'ja',
            '珈琲とｺｰﾋｰ': 'ja',
            'ｺｰﾋｰ': 'ja',
            'Rain ☂ "at" 3': 'en',
            'Café at Dusk': 'en',
        }.items():
            with self.subTest(title=title):
                self.six(language, '--title', title)
        for title, said, language in (
            ('夏祭', 'ja', 'ja'),
            ('鬆餅の家', 'zh', 'zh-TW'),
            ('夏祭り', 'en', 'en'),
            ('夏祭り', 'ko', 'ko'),
            ('Nap', 'JA_jp', 'ja'),
            ('Nap', 'zh-TW', 'zh-TW'),
            ('Nap', ' ZH_Hant ', 'zh-TW'),
            ('Nap', 'zh-Hant-HK', 'zh-TW'),
            ('Nap', 'zh-CN', 'zh-CN'),
            ('Nap', 'zh_Hans', 'zh-CN'),
            ('Nap', 'zh-SG', 'zh-CN'),
            ('Nap', 'zh-Hant-SG', 'zh-TW'),  # the script goes before the place
            ('Nap', 'zh-Hans-TW', 'zh-CN'),
            ('雨後的便利商店', 'ZH-hans-cn', 'zh-CN'),
            ('夏祭り', 'fr', 'en'),  # no page is in it
            ('夏祭り', 'yue-Hant-HK', 'en'),
            ('夏祭り', '', 'ja'),
        ):
            with self.subTest(title=title, said=said):
                self.six(language, '--title', title, '--language', said)

    def test_what_it_refuses_it_says_in_one_sentence(self):
        for words, sentence in (
            ((), '--title "<title>"'),
            (('--title', '   '), '--title "<title>"'),
            (('--title', 'Nap', '--draw', '0'), 'a whole number from 1, not 0.0'),
            (('--title', 'Nap', '--draw', '-1'), 'a whole number from 1, not -1.0'),
            (('--title', 'Nap', '--draw', '1.0000001'), 'a whole number from 1, not 1.0000001'),
        ):
            with self.subTest(words=words):
                code, result, text, printed = self.run_title(*words)
                self.assertEqual((code, result['result'], result['status'], text, printed), (1, 1, 'failed', None, ''))
                self.assertIn(sentence, result['message'])

    def test_every_example_is_whole_in_every_language(self):
        self.assertEqual(len(DATA['examples']), 18)
        self.assertEqual(len(EXAMPLES), 18, 'an id twice')
        for language, said in DATA['languages'].items():
            self.assertEqual(len(said['rules']), 6)
            self.assertIn("song.project['comment']", said['rules'][-1])  # where the second title goes
            lines = [said['heading'], said['example'], *said['rules']]
            for name, example in EXAMPLES.items():
                thing, title = example[language]['thing'], example[language]['title']
                with self.subTest(language=language, example=name):
                    self.assertFalse(set(thing + title) & set('[]〔〕'), 'something left to fill')
                    self.assertTrue(thing.strip() and title.strip())
                    self.assertTrue(short(title, language), title)
                lines += [thing, title]
            self.assertEqual(len(lines), len(set(lines)), 'a line twice')
            for page in CODE_PAGES[language]:
                ''.join(lines).encode(page)  # each line shows whole there
        for language, own, wish in (  # the title is in the user's language, not the examples', but for a wish of theirs
            (
                'en',
                "in the language the user speaks with you, whatever language these examples and the piece's own title are in",
                'Where they have asked for a word, a style or another language, follow that first',
            ),
            (
                'zh-TW',
                '用使用者跟你說話的語言來寫，不管這些例子和曲子原本的曲名是哪種語言',
                '使用者說過想要什麼字眼、風格或別的語言，就以使用者說的為準',
            ),
            (
                'zh-CN',
                '用户用什么语言跟你说话，就用什么语言来写，不管这些例子和曲子原来的曲名是哪种语言',
                '用户说过想要什么字眼、风格或别的语言，就以用户说的为准',
            ),
            (
                'ja',
                '例や曲の本来の題名がどの言語でも、ユーザーがあなたと話している言語で書く',
                '言葉や作風、別の言語の指定があれば、それを優先する',
            ),
            (
                'ko',
                '예시나 곡의 원래 제목이 어느 언어이든, 사용자가 당신과 이야기하는 언어로 쓴다',
                '사용자가 특정 표현이나 분위기, 언어를 요청했다면 그 요청을 우선한다',
            ),
        ):
            self.assertIn(own, DATA['languages'][language]['rules'][4])
            self.assertIn(wish, DATA['languages'][language]['rules'][4])
        # unsaid, those who write in Chinese fall into the grand manner it has of its own
        for language, tone in (('zh-TW', '日系的中二'), ('zh-CN', '日系中二')):
            chinese = DATA['languages'][language]
            for line, register in (
                (chinese['heading'], '日系中二'),
                (chinese['rules'][1], '不是句子'),
                (chinese['rules'][2], tone),
            ):
                self.assertIn(register, line)

    def test_each_readme_shows_what_the_program_prints(self):
        for language, name in READMES.items():
            readme = (ROOT / name).read_text(encoding='utf-8')
            table = [row.strip('| ').split(' | ') for row in readme.splitlines() if row.startswith('| ')]
            for piece, second in table[2:5]:  # below the heading and its rule
                with self.subTest(readme=name, piece=piece):
                    self.assertTrue(short(second, language), second)
                    of_examples = set().union(*(words(e[language]['title'], language) for e in EXAMPLES.values()))
                    self.assertFalse(words(second, language) & of_examples, 'a word of an example in it')
            with self.subTest(readme=name):
                command, shown = (block.split('```')[0] for block in readme.split('```text\n')[1:3])
                said = re.findall(r'(--title|--language) ("[^"]+"|\S+)', command)
                text = self.run_title(*(word.strip('"') for option in said for word in option))[2]
                self.assertEqual(shown, ''.join(text.splitlines(keepends=True)[:7]))

    def test_each_readme_says_the_three_ways(self):
        for name in READMES.values():
            with self.subTest(readme=name):
                readme = (ROOT / name).read_text(encoding='utf-8')
                for other in READMES.values():
                    self.assertEqual(f']({other})' in readme.splitlines()[2], other != name)
                blocks = [block.split('```')[0] for block in readme.split('```text\n')[1:]]
                # automatic: the lines for the user's standing instructions, which hold while the plugin is enabled
                (lines,) = (block for block in blocks if "song.project['comment']" in block)
                self.assertIn('chuuni-titles', lines)
                self.assertIn('AGENTS.md', readme)
                # asked first is a sentence for the agent; off is a command, which the plugin's own name is in
                (off,) = (block for block in blocks if ' plugin disable ' in block)
                self.assertEqual(
                    off,
                    'python "<skill>/scripts/studio.py" plugin disable chuuni-titles'
                    ' --config ~/.music-skill/titles-enabled.json --output ~/.music-skill/titles-off.json\n',
                )
                self.assertEqual(sum(line.startswith('> ') for line in readme.splitlines()), 2)

    def test_the_manifest_fits_the_files_and_the_program(self):
        for name, sha256 in MANIFEST['files'].items():
            self.assertEqual(
                hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), sha256, f'{name}: plugin check --write-files'
            )
        self.assertIn('LICENSE', MANIFEST['files'])  # MIT asks that every copy carries it
        self.assertEqual(TITLE['step'], 'words')  # a step of the skill's workflow: the agent offers the command there
        asked = next(a['help'] for a in TITLE['args'] if a['name'] == '--language')  # which the agent alone knows
        self.assertIn('the language the user speaks with you', asked)
        self.assertIn('write the second title in it', asked)
        self.assertFalse(TITLE.get('reads_project') or TITLE.get('reads_render'))  # the jobs above give it neither
        self.assertEqual(
            {a['name']: a['type'] for a in TITLE['args']}, {'--title': 'text', '--language': 'text', '--draw': 'number'}
        )


if __name__ == '__main__':
    unittest.main()
