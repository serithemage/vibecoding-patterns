"""Build a portable Korean tutorial from seven Markdown lessons."""
from pathlib import Path
import csv
import json
import re
import subprocess

root = Path(__file__).resolve().parents[1]
source = root / 'tutorial'
dest = root / 'docs/vibe-coding-tutorial'
chapters = [
    (1,4,'명단과 XY 문제'), (5,10,'인터뷰와 의도 문서'),
    (11,13,'하네스와 MCP'), (14,18,'정책과 자동 검사'),
    (19,20,'GitHub와 배포'), (21,22,'AI 도구 비교'), (23,27,'팀과 클라우드')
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

def picture(name, desc):
    svg = (root/'assets/art'/f'{name}.svg').read_text()
    return svg.replace('<svg ',f'<svg role="img" aria-label="{desc}" ',1)

def build_tutorial(fonts_css,licenses):
    files=sorted(source.glob('[0-9][0-9]-*.md'))
    assert len(files)==len(chapters)
    nav, body=[],[]
    for i,(file,(start,end,title)) in enumerate(zip(files,chapters),1):
        nav.append(f'<a href="#part{i}"><b>{i:02}</b>{title}</a>')
        article=subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none','--shift-heading-level-by=1',str(file)],text=True)
        article=article.replace('<!-- demo -->',demo).replace('<!-- tests -->',tests)
        article=re.sub(r'<!-- figure:(\w+) -->',lambda m:'<figure>'+picture(m[1],title)+'</figure>',article)
        body.append(f'<section id="part{i}"><div class="line"><span>{i:02} / 07</span><a href="../index.html#{start}">슬라이드 {start}–{end}장 ↗</a></div>{article}</section>')
    dest.mkdir(parents=True,exist_ok=True)
    with (source/'meetup.csv').open() as f:
        rows=list(csv.reader(f))[1:]
    (dest/'meetup.csv').write_text((source/'meetup.csv').read_text(),encoding='utf-8-sig')
    lab=(source/'lab.js').read_text().replace('__ROWS__',json.dumps(rows,ensure_ascii=False))
    page=(source/'page.html').read_text()
    for key,value in [('FONTS',fonts_css),('HERO',picture('people','같은 이름에 서로 다른 주소를 가진 두 신청자')),('NAV',''.join(nav)),('CONTENT',''.join(body)),('SCRIPT',lab)]:
        page=page.replace(f'__{key}__',value)
    (dest/'index.html').write_text(page.replace('</style>',f'</style><!--\n{licenses}\n-->'))
