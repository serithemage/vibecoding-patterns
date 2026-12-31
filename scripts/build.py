"""Regenerate Marp figures and the self-contained Pages preview."""
from base64 import b64encode
from tempfile import TemporaryDirectory
from metr import chart
from sharing import with_sharing
from tutorial import build_tutorial
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
art = root / 'assets/art'
art.mkdir(exist_ok=True)
subprocess.run(['node', 'scripts/illustrations.mjs'], cwd=root, check=True)

for scale in ('log','linear'):
    (art/f'{scale}.svg').write_text(chart(scale=='linear'))

# Marp alone exports static images. Embed both charts as actual SVG nodes
# so the presentation can interpolate their coordinates, even offline.
def inline(match):
    name, alt = match.groups()
    svg = (art / f'{name}.svg').read_text()
    kind = 'qr' if name.startswith('qr_') else 'drawing'
    return svg.replace('<svg ', f'<svg role="img" aria-label="{alt}" class="{kind} {name}" ', 1)

with TemporaryDirectory() as tmp:
    raw = Path(tmp) / 'slides.html'
    subprocess.run(['marp', 'slides.md', '-o', str(raw)], cwd=root, check=True)
    html = raw.read_text()

html = re.sub(r'<img src="assets/art/(\w+)\.svg" alt="([^"]*)"\s*/?>', inline, html)
if any(html.count(f'class="drawing {scale}"') != 1 for scale in ('log', 'linear')):
    raise ValueError('Expected one inline METR SVG per scale. Check Marp markup.')
if 'src="assets/art/' in html:
    raise ValueError('Missing inline slide artwork')

# Marp repeats the theme inside each slide. Keep just the global font faces.
fonts = root / 'assets/fonts'
html = re.sub(r'@font-face\s*\{[^{}]*&quot;assets/fonts/[^{}]*\}', '', html)
for font in fonts.glob('*.woff2'):
    path = font.relative_to(root).as_posix()
    if html.count(path) != 1:
        raise ValueError(f'Expected one global font declaration for {path}')
    html = html.replace(path,'data:font/woff2;base64,'+b64encode(font.read_bytes()).decode())
licenses = '\n'.join(f.read_text() for f in sorted(fonts.glob('*OFL.txt')))
style = """<style>
section > .slide-clock {
  position: absolute; top: 12px; right: 22px; z-index: 1;
  font: 400 22px/1 D2Coding, monospace; letter-spacing: 0;
  color: inherit; pointer-events: none; user-select: none;
}
@media print { section > .slide-clock { display: none } }
.bespoke-marp-parent:has(.bespoke-marp-active :is(.metr,.links)) > .bespoke-marp-osc {
  bottom: 3px !important; left: 70% !important;
}
</style>"""
html = html.replace('</head>', f'{style}<!--\n{licenses}\n-->\n</head>')
motion = (root / 'scripts/motion.js').read_text()
html = html.replace('</body>', f'<script>{motion}</script></body>')
out = root / 'docs/index.html'
out.parent.mkdir(exist_ok=True)
out.write_text(with_sharing(html))
alias = root / 'review.html'
if not alias.exists() and not alias.is_symlink():
    alias.symlink_to(out.relative_to(root))
if alias.resolve() != out:
    raise ValueError('review.html must link to docs/index.html. Check for a stale copy.')

font_css = '\n'.join(re.findall(r'@font-face\s*\{[^{}]*data:font/woff2[^{}]*\}', html))
assert font_css.count('@font-face') == 3
build_tutorial(font_css, licenses)
