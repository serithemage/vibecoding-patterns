"""METR Horizon 1.1 p50, https://metr.org/time-horizons/ (2026-09-08)."""
from pathlib import Path
from csv import DictReader
from datetime import date
from math import exp, log
from statistics import linear_regression
from xml.sax.saxutils import escape

def x(day):
    return 98 + (date.fromisoformat(day) - date(2019,1,1)).days * .36

# Label positions in the two views. Only the callouts move off the data coordinates.
labels = {
    'GPT-2': (148,393,405), 'GPT-3': (283,350,405),
    'GPT-3.5': (519,303,405), 'GPT-4': (635,243,405),
    'GPT-4o': (740,232,381), 'o1-preview': (754,200,341),
    'o1': (822,173,307), 'o3': (864,146,273),
    'GPT-5': (897,122,242), 'Claude Opus 4.6': (880,94,172),
    'Claude Mythos Preview (early)': (890,65,68),
    'GPT-5.2 (high)': (1099,188,276),
    'Gemini 3 Pro': (1085,230,385),
}
short = {'Claude Mythos Preview (early)':'Mythos Preview (초기)', 'GPT-5.2 (high)':'GPT-5.2'}
ink,teal,rust = '#162e42','#007366','#c04521'

def text(x,y,t,size=19,color=ink,anchor='middle'):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" fill="{color}" '
            f'font-size="{size}" font-weight="600">{escape(t)}</text>')

def chart(linear):
    with (Path(__file__).resolve().parents[1] / 'assets/metr.csv').open(encoding='utf-8') as f:
        rows=list(DictReader(f))
    best=0
    frontier={}
    for r in rows:
        m=float(r['minutes'])
        if m>best:
            best=m
            frontier[x(r['date'])]=log(m)
    slope,intercept=linear_regression(frontier.keys(),frontier.values())
    low=min(float(r['minutes']) for r in rows)/2
    def y(m):
        frac=m/(1.1*best) if linear else log(max(low,m)/low)/log(64*60/low)
        return 439-387*min(1,max(0,frac))
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1176 518" font-family="Apple SD Gothic Neo,Malgun Gothic,sans-serif" letter-spacing="0">']
    add=out.append
    add(text(98,24,'전문가의 과제 수행 시간',20,ink,'start'))
    add(text(425,24,'●  출시 당시 최고 기록',18,teal))
    add(text(634,24,'●  그 외 모델',18,'#527b78'))
    add(text(866,24,'세로선은 95% 신뢰구간, 점선은 추세선',18))
    h=y(960)-52
    add(f'<rect x="98" y="52" width="1060" height="{h:.2f}" fill="#ffcd59" opacity=".24"/>')
    add(text(115,80,'16시간 초과 구간은 측정 신뢰도가 낮습니다',18,rust,'start'))
    for year in range(2019,2027):
        xx=x(f'{year}-01-01')
        add(f'<path d="M{xx:.2f} 52V439" stroke="#e9e3d7"/>')
        add(text(xx,473,str(year)))
    add(text(1155,473,'출시 연도',18,ink,'end'))
    # A common set of tick nodes lets the browser move shared ticks and fade the rest.
    for t,label in [(0,'0'),(4/60,'4초'),(.6,'36초'),(6,'6분'),(60,'1시간'),(240,'4시간'),(480,'8시간'),(720,'12시간'),(960,'16시간')]:
        visible=t in (0,240,480,720,960) if linear else t not in (0,480,720)
        add(f'<g transform="translate(0 {y(t):.2f})" opacity="{int(visible)}"><path d="M98 0H1158" stroke="#d5d8ce"/>{text(84,7,label,19,teal,"end")}</g>')
    trend=[]
    for i in range(121):
        xx=min(frontier)+(max(frontier)-min(frontier))*i/120
        m=exp(slope*xx+intercept)
        if m<low:
            xx=(log(low)-intercept)/slope
            m=low
        trend.append(f'{xx:.2f},{y(m):.2f}')
    add(f'<polyline points="{" ".join(trend)}" stroke="{teal}" opacity=".75" fill="none" stroke-dasharray="7 6" stroke-width="2.5"/>')
    dots=[]
    names=[]
    for r in rows:
        xx=x(r['date'])
        m=float(r['minutes'])
        yy=y(m)
        lo,hi=y(float(r['low'])),y(float(r['high']))
        name=r['name']
        c=rust if m>960 else teal if xx in frontier and log(m)==frontier[xx] else '#87bcb1'
        add(f'<path d="M{xx:.2f} {lo:.2f}V{hi:.2f}m-4 0h8M{xx-4:.2f} {lo:.2f}h8" fill="none" stroke="{c}" stroke-width="1.6" opacity=".38"/>')
        if name in labels:
            tx,ly,sy=labels[name]
            ty=sy if linear else ly
            add(f'<line x1="{xx:.2f}" y1="{yy:.2f}" x2="{tx}" y2="{ty-6}" stroke="#81958f" stroke-width="1.3"/>')
            names.append(text(tx,ty,short.get(name,name),20,rust if m>960 else ink))
        tip=f'{name} · {r["date"]} · {m:.2f}분 (95% 신뢰구간 {float(r["low"]):.2f}–{float(r["high"]):.2f}분)'
        # The November 18/19 estimates are less than half a pixel apart.
        # Show the second as a smaller concentric point at its true position.
        radius={'gemini_3_pro':9,'gpt_5_1_codex_max_inspect':4}.get(r['model'],6.4)
        dots.append(f'<circle data-model="{r["model"]}" cx="{xx:.2f}" cy="{yy:.2f}" r="{radius}" fill="{c}" stroke="#fffaf0" stroke-width="1.5"><title>{escape(tip)}</title></circle>')
    out.extend(dots)
    add('<g stroke="#fffaf0" stroke-width="5" paint-order="stroke" stroke-linejoin="round">'+''.join(names)+'</g>')
    return '\n'.join(out+['</svg>'])
