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

calculator = """<div id="batch" class="lab">
<div class="actions">
<label>동시 태스크 수 <select id="parallelism"><option>1</option><option>10</option><option>20</option><option>100</option><option>500</option><option selected>2000</option></select></label>
<label>태스크당 처리 속도 <select id="speed"><option value="10">10 MB/s</option><option value="25">25 MB/s</option><option value="50" selected>50 MB/s</option><option value="100">100 MB/s</option></select></label>
</div>
<table aria-label="1 PB 처리 예상 시간과 컴퓨팅 비용"><thead><tr><th>실행 방식</th><th>소요 시간</th><th>컴퓨팅 비용</th></tr></thead><tbody id="estimate"></tbody></table>
<output id="required" aria-live="polite"></output>
<p>1 PB 전체를 읽는 이론값입니다. 대기·중단·저장·네트워크 비용은 제외합니다. 여기서는 AWS 자원을 생성하지 않습니다.</p>
<button id="baseline" class="secondary">26장 가정으로 초기화</button></div>"""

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
        article=article.replace('<!-- batch-calculator -->',calculator)
        article=re.sub(r'<!-- figure:(\w+) -->',lambda m:'<figure>'+picture(m[1],'완료한 파일을 남기고 중단 지점부터 다시 실행' if m[1]=='spot' else title)+'</figure>',article)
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
