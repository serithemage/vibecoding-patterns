"""Build a portable Korean tutorial from seven Markdown lessons."""
from pathlib import Path
from html import escape
from sharing import with_sharing
import csv
import json
import re
import subprocess

root = Path(__file__).resolve().parents[1]
source = root / 'tutorial'
dest = root / 'docs/vibe-coding-tutorial'
chapters = [
    (1,5,'패턴 언어와 AI의 능력'), (6,11,'질문과 의도 공학'),
    (12,14,'하네스와 도구 연결'), (15,19,'정책과 테스트 자동화'),
    (20,21,'변경 이력과 배포'), (22,23,'AI 도구를 고르는 기준'), (24,29,'개인 도구와 클라우드')
]
demo = """<div id="practice" class="lab">
<div class="actions"><label for="rule">중복으로 볼 기준</label>
<select id="rule"><option value="name">이름</option><option value="email">이메일 주소</option><option value="event">행사 번호 + 이메일 주소</option></select></div>
<table aria-label="가상 신청 명단"><thead><tr><th>행사</th><th>이름</th><th>이메일</th><th>처리 결과</th></tr></thead><tbody id="sample"></tbody></table>
<div class="actions"><button id="run">초안 만들기</button><button id="reset" class="secondary">초기화</button><a href="meetup.csv" download>CSV 받기</a></div>
<output id="summary" aria-live="polite"></output></div>"""
tests = """<div id="checks" class="lab">
<div class="actions"><button id="before" class="secondary">수정 전 검사</button><button id="after">수정 후 검사</button></div>
<table aria-label="버전별 테스트 결과"><thead><tr><th>검사 조건</th><th>기대 초안</th><th>실제 추가</th><th>판정</th></tr></thead><tbody id="test-results"></tbody></table>
<output id="verdict" aria-live="polite"></output></div>"""

calculator = """<div id="batch" class="lab">
<div class="actions">
<label>동시 태스크 수 <select id="parallelism"><option>1</option><option>10</option><option>20</option><option>100</option><option>500</option><option selected>2000</option></select></label>
<label>태스크당 처리 속도 <select id="speed"><option value="10">10 MB/s</option><option value="25">25 MB/s</option><option value="50" selected>50 MB/s</option><option value="100">100 MB/s</option></select></label>
</div>
<table aria-label="1 PB 처리 예상 시간과 컴퓨팅 비용"><thead><tr><th>실행 방식</th><th>소요 시간</th><th>컴퓨팅 비용</th></tr></thead><tbody id="estimate"></tbody></table>
<output id="required" aria-live="polite"></output>
<p>1 PB 전체를 읽는 이론값입니다. 대기·중단·저장·네트워크 비용은 제외합니다. 여기서는 AWS 자원을 생성하지 않습니다.</p>
<button id="baseline" class="secondary">27장 가정으로 초기화</button></div>"""

def picture(name, desc):
    svg = (root/'assets/art'/f'{name}.svg').read_text()
    return svg.replace('<svg ', f'<svg role="img" aria-label="{escape(desc)}" ', 1)


def figure(match):
    name, caption = match.groups()
    kind = 'chart' if name in ('log', 'linear') else 'sketch'
    return (f'<figure class="{kind}"><div class="paper">{picture(name, caption)}</div>'
            f'<figcaption>{escape(caption)}</figcaption></figure>')


def markdown(text):
    return subprocess.check_output(
        ['pandoc', '-f', 'gfm', '-t', 'html5', '--wrap=none', '--shift-heading-level-by=1'],
        input=text, text=True)


def build_tutorial(fonts_css, licenses):
    files = sorted(source.glob('[0-9][0-9]-*.md'))
    slides = (root/'slides.md').read_text().split('\n---\n')[1:]
    assert len(files) == len(chapters) and len(slides) == chapters[-1][1]
    nav, body = [], []
    for i, (file, (start, end, title)) in enumerate(zip(files, chapters), 1):
        nav.append(f'<a href="#part{i}"><b>{i:02}</b>{title}</a>')
        intro, *passages = re.split(r'^## (\d+)\. (.+)\n', file.read_text(), flags=re.M)
        assert list(map(int, passages[::3])) == list(range(start, end+1)), file
        body.append(f'<section id="part{i}"><div class="line"><span>제{i}부</span>'
                    f'<a href="../index.html#{start}">슬라이드 {start}–{end}장 ↗</a></div>{markdown(intro)}')
        notes = []
        for number, heading, text in zip(passages[::3], passages[1::3], passages[2::3]):
            n = int(number)
            slide = slides[n-1]
            timing, note = re.search(r'<!-- (\d\d:\d\d–\d\d:\d\d) \| (.+?) -->', slide).groups()
            url = f'../index.html#{n}'
            notes.append(f'<p><a href="{url}">{number}장 · {timing}</a><br>{escape(note)}</p>')
            if '<!-- prompt -->' in text:
                prompt = re.search('^> (.+)$', slide, re.M)[1].replace('<br>', ' ')
                text = text.replace('<!-- prompt -->', '> '+prompt)
            if '<!-- batch-table -->' in text:
                table = '\n'.join(row for row in slide.splitlines() if row.startswith('|'))
                text = text.replace('<!-- batch-table -->', table)
            article = re.sub(r'<!-- figure:(\w+) \| (.+?) -->', figure, markdown(text))
            body.append(f'<article id="slide{n}"><h3><a href="{url}" aria-label="슬라이드 {n}장 열기">{number} ↗</a>'
                        f'{escape(heading)}</h3>{article}</article>')
        body.append('<details class="notes"><summary>발표자 노트 원문 · '
                    f'{start}–{end}장</summary>{"".join(notes)}</details></section>')
    dest.mkdir(parents=True, exist_ok=True)
    with (source/'meetup.csv').open() as f:
        rows = list(csv.reader(f))[1:]
    (dest/'meetup.csv').write_text((source/'meetup.csv').read_text(), encoding='utf-8-sig')
    lab = (source/'lab.js').read_text().replace('__ROWS__', json.dumps(rows, ensure_ascii=False))
    page = (source/'page.html').read_text()
    for key, value in [('FONTS', fonts_css), ('HERO', picture('cook', '밀봉한 재료를 일정한 온도의 물에서 익히는 수비드')),
                       ('NAV', ''.join(nav)), ('CONTENT', ''.join(body)), ('SCRIPT', lab),
                       ('DEMO',demo), ('TESTS',tests), ('CALCULATOR', calculator)]:
        page = page.replace(f'__{key}__', value)
    page = with_sharing(page, guide=True)
    (dest/'index.html').write_text(page.replace('</style>', f'</style><!--\n{licenses}\n-->'))
