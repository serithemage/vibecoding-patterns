"""Static social metadata for both pages. Run directly to redraw PNGs with Chrome."""
from base64 import b64encode
from html import escape, unescape
from pathlib import Path
import json
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / 'docs' / 'media'
BASE = 'https://serithemage.github.io/vibecoding-patterns/'
TITLE = '비개발자를 위한 바이브 코딩 패턴과 팁'


def with_sharing(html, *, guide=False):
    """Place crawler-readable links before Marp's inline CSS and fonts."""
    path = 'vibe-coding-tutorial/' if guide else ''
    media = '../media/' if guide else 'media/'
    filename = 'guide.png' if guide else 'slides.png'
    for name in (filename, 'favicon.svg', 'favicon-32.png', 'apple-touch-icon.png'):
        if not (MEDIA / name).is_file():
            raise FileNotFoundError(f'{name} missing. Run python3 scripts/sharing.py')
    url = BASE + path
    image = BASE + 'media/' + filename
    title = escape(unescape(re.search(r'<title>(.*?)</title>', html)[1]))
    desc = (re.search(r'<meta name="description" content="([^"]+)">', html)[1]
            if guide else 'AI에게 일을 맡길 때 쓰는 개발자의 표현을 밋업 사례와 손그림으로 소개합니다. AMC 첫 밋업 · 정도현')
    # Replace the defaults from Marp and the tutorial rather than duplicating tags.
    html = re.sub(r'<meta (?:property="og:(?:title|type)"|name="(?:twitter:card|description)") content="[^"]*">', '', html)
    tags = f"""<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" sizes="32x32" href="{media}favicon-32.png">
<link rel="icon" type="image/svg+xml" sizes="any" href="{media}favicon.svg">
<link rel="apple-touch-icon" sizes="180x180" href="{media}apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{title}">
"""
    # review.html is a symlink and the downloaded slides can live anywhere.
    # Give file:// viewers local icon data without changing public icon URLs.
    icons = {}
    for name in ('favicon.svg', 'favicon-32.png', 'apple-touch-icon.png'):
        mime = 'image/svg+xml' if name.endswith('.svg') else 'image/png'
        icons[media + name] = f'data:{mime};base64,' + b64encode((MEDIA / name).read_bytes()).decode()
    tags += f"""<script>
if (location.protocol === 'file:') {{
  const icons = {json.dumps(icons)}
  for (const link of document.querySelectorAll('link[rel*="icon"]')) {{
    link.href = icons[link.getAttribute('href')]
  }}
}}
</script>"""
    return html.replace('<style>', tags + '<style>', 1)


def card(guide):
    font = b64encode((ROOT / 'assets/fonts/Gaegu-Bold.woff2').read_bytes()).decode()
    drawing = (ROOT / 'assets/art' / ('cook.svg' if guide else 'cover.svg')).read_text()
    bg, ink, accent, highlight = (('#fffaf0', '#162e42', '#007366', '#bd4800') if guide
                                  else ('#162e42', '#fffaf0', '#72e5be', '#ffac60'))
    return f"""<!doctype html><html lang="ko"><meta charset="utf-8"><title>{TITLE}</title>
<style>
@font-face{{font-family:Gaegu;src:url(data:font/woff2;base64,{font});font-weight:700}}
body{{margin:0;background:{bg};color:{ink};font:700 40px/1.05 Gaegu;letter-spacing:-1.5px}}
main{{width:1200px;height:630px;display:flex;align-items:center;box-sizing:border-box;padding:0 75px}}
div{{flex:1}}svg{{width:455px;height:494px}}
h1{{font-size:97px;letter-spacing:-5px;line-height:1.06;margin:30px 0 26px}}
span{{color:{highlight}}}b{{color:{accent};font-weight:700}}
</style>
<main><div><b>AMC 첫 밋업　/　{'발표 해설' if guide else '발표 자료'}</b>
<h1>비개발자를 위한<br><span>바이브 코딩</span><br>패턴과 팁</h1>
정도현　·　2026. 12. 29.</div>{drawing}</main></html>"""


def render():
    chrome = (shutil.which('google-chrome') or shutil.which('chromium') or
              '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
    icon = (MEDIA / 'favicon.svg').read_text()
    with TemporaryDirectory() as tmp:
        page = Path(tmp) / 'preview.html'
        for name, w, h, markup in [
            ('slides', 1200, 630, card(False)), ('guide', 1200, 630, card(True)),
            ('favicon-32', 32, 32, icon), ('apple-touch-icon', 180, 180, icon)
        ]:
            if w == h:
                markup = '<style>body{margin:0;background:#162e42}svg{width:100%;display:block}</style>' + markup
            page.write_text(markup)
            subprocess.run([chrome, '--headless', '--disable-gpu', '--no-first-run',
                            f'--user-data-dir={tmp}/profile', '--force-device-scale-factor=1',
                            '--hide-scrollbars', '--virtual-time-budget=1500', f'--window-size={w},{h}',
                            f'--screenshot={MEDIA / (name + ".png")}', page.as_uri()], check=True)


if __name__ == '__main__':
    render()
