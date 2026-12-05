#!/usr/bin/env python3
"""BE MY AURA 공통 머리(상단 바 + 전체 화면 메뉴 + 오른쪽 세로 탭) (2026-12-05).
구성은 Plus X(plus-ex.com) 방식: 왼쪽 로고 / 가운데 페이지 이름 / 오른쪽 네모 메뉴 버튼, 열면 큰 글씨 메뉴.
메뉴 이름은 한국어 화면에서도 영어로 둡니다.
build.py 가 작업 페이지를 만들 때 쓰고, 직접 실행하면 손으로 쓴 페이지(index/about/commissions/connection)를 갱신합니다.
"""
import os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_W = json.load(open(os.path.join(ROOT, 'data', 'works.json'), encoding='utf-8'))['works']
N_WORKS = len(_W)

FONT_LINKS = '''<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500&family=Inter+Tight:ital,wght@0,500;0,600;0,700;0,800;1,500&family=Instrument+Serif:ital@0;1&display=swap">'''

# (파일, 메뉴 이름, 가운데 제목, 숫자 표시)
PAGES = [
    ('work.html', 'Work', f'{N_WORKS} Specimens', N_WORKS),
    ('about.html', 'About', 'Lee Sanhee', None),
    ('commissions.html', 'Commissions', 'Commissions', 3),
    ('connection.html', 'Connection', 'Open to work', None),
]
SIDE = [  # 오른쪽 작은 메뉴: (주소, 이름, 설명)
    ('resume.pdf', 'Résumé', 'One page, PDF.'),
    ('Lee-Sanhee-Portfolio-2026.pdf', 'Portfolio PDF', '12 pages of selected work.'),
    ('https://auraseoul.kr', 'AURA SEOUL Studio', 'Web & brand commissions, prices and process.'),
]
NEXT = {'index.html': 'work.html', 'work.html': 'about.html', 'about.html': 'commissions.html',
        'commissions.html': 'connection.html', 'connection.html': 'work.html'}
TITLE = {'index.html': 'Specimen Archive'}


# 로딩 화면: 같은 탭에서 처음 열 때 한 번만. 스크립트가 없거나 움직임 줄이기를 켠 사람에게는 나오지 않습니다.
LOADER_FLAG = '<script id="bmLoaderFlag">try{if(!sessionStorage.getItem("bma-seen")&&!matchMedia("(prefers-reduced-motion: reduce)").matches){document.documentElement.classList.add("bm-loading");window.__bmT0=Date.now();setTimeout(function(){document.documentElement.classList.remove("bm-loading")},9000)}}catch(e){}</script>'


def head_links(up):
    return f'{LOADER_FLAG}\n{FONT_LINKS}\n<link rel="stylesheet" href="{up}assets/menu.css">'


def loader():
    import html as _h
    names = '|'.join(f"{w['no']} · {w['title']}" for w in _W)
    return (f'<div class="bm-loader" id="bmLoader" aria-hidden="true" data-names="{_h.escape(names, quote=True)}">'
            '<div class="ld-top"><span class="ld-brand"><i></i>BE MY AURA</span><span class="ld-meta">Specimen Archive · Lee Sanhee</span></div>'
            '<div class="ld-mid"><span class="ld-k">Now loading</span><span class="ld-spec" id="bmLdSpec">SPEC-000 · BE MY AURA</span></div>'
            '<div class="ld-bot"><span class="ld-num"><b id="bmLdNum">000</b><sup>%</sup></span><span class="ld-meta">Daejeon, KR · 2026</span></div>'
            '<span class="ld-line"><i id="bmLdLine"></i></span></div>\n')


def bar(up, cur, here=None):
    me = next((p for p in PAGES if p[0] == cur), None)
    here = here or (me[2] if me else TITLE.get(cur, 'BE MY AURA'))
    big = ''
    for f, name, _, n in PAGES:
        cur_attr = ' aria-current="page"' if f == cur else ''
        badge = f'<sup>{n}</sup>' if n else ''
        big += f'<li><a href="{up}{f}"{cur_attr}><span class="w">{name}</span>{badge}</a></li>'
    side = ''
    for href, name, desc in SIDE:
        ext = href.startswith('http')
        h = href if ext else up + href
        side += (f'<li><a href="{h}"{" target=\"_blank\" rel=\"noopener\"" if ext else ""}>'
                 f'<b>{name}</b><span>{desc}</span></a></li>')
    lang = '<button class="lang" type="button" aria-label="KO EN"><span data-l="ko">KO</span><span data-l="en">EN</span></button>'
    return loader() + f'''<header class="bm-bar" id="bmBar">
  <a class="bm-brand" href="{up}index.html" aria-label="BE MY AURA home"><i></i><span>BE MY AURA</span></a>
  <span class="bm-here">{here}</span>
  <button class="bm-menu-btn" type="button" aria-expanded="false" aria-controls="bmMenu" aria-label="Menu"><span class="bm-lines" aria-hidden="true"></span></button>
</header>
<a class="bm-tab" href="{up}resume.pdf" target="_blank" rel="noopener"><b>R.</b><span>Résumé</span></a>
<div class="bm-menu" id="bmMenu" aria-hidden="true">
  <nav class="bm-big" aria-label="Menu"><ol>{big}</ol></nav>
  <ul class="bm-side">{side}</ul>
  <div class="bm-menu-foot"><span class="links"><a href="mailto:alonewd0@gmail.com">Email</a><a href="https://www.linkedin.com/in/sanhee-lee/" target="_blank" rel="noopener">LinkedIn</a><a href="https://www.behance.net/onewo1" target="_blank" rel="noopener">Behance</a><span>© 2026 Lee Sanhee. Daejeon, KR</span></span><span class="bm-lang">Language {lang}</span></div>
</div>
'''


def next_link(up, cur):
    nf = NEXT.get(cur)
    if not nf: return ''
    n = next(p for p in PAGES if p[0] == nf)
    return f'''<a class="bm-next" href="{up}{nf}"><span class="k">Next</span><span class="t">{n[1]}<i>→</i></span></a>
'''


def script(up):
    return f'<script src="{up}assets/menu.js"></script>\n'


def apply_static(root=ROOT):
    for f in ['index.html', 'about.html', 'commissions.html', 'connection.html']:
        p = os.path.join(root, f); H = open(p, encoding='utf-8').read()
        if 'id="bmBar"' in H:
            H = re.sub(r'(?:<div class="bm-loader".*?</div>\n)?<header class="bm-bar" id="bmBar">.*?<div class="bm-menu" id="bmMenu".*?\n</div>\n', lambda m: bar('', f), H, count=1, flags=re.S)
            H = re.sub(r'<a class="bm-next" href="[^"]*">.*?</a>\n', lambda m: next_link('', f), H, count=1, flags=re.S)
            H = re.sub(r'<script id="bmLoaderFlag">.*?</script>\n', '', H, count=1)
            if True:
                H = H.replace('<link rel="stylesheet" href="assets/menu.css">', LOADER_FLAG + '\n<link rel="stylesheet" href="assets/menu.css">', 1)
            if 'family=Inter+Tight' not in H:
                H = re.sub(r'<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus.*?\n<link rel="stylesheet" href="assets/menu.css">', lambda m: head_links(''), H, count=1, flags=re.S)
        else:
            H = re.sub(r'<header class="nav wrap"[^>]*>.*?</header>\n?', '', H, count=1, flags=re.S)
            H = re.sub(r'\n?\s*<nav class="label" aria-label="주 메뉴">.*?</nav>', '', H, count=1, flags=re.S)
            H = H.replace('</head>', head_links('') + '\n</head>', 1)
            H = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + '\n' + bar('', f), H, count=1)
            H = H.replace('<footer class="foot wrap">', next_link('', f) + '<footer class="foot wrap">', 1)
            H = H.replace('<script src="assets/lang.js"></script>', script('') + '<script src="assets/lang.js"></script>', 1)
        open(p, 'w', encoding='utf-8').write(H)
        print('menu:', f)


if __name__ == '__main__':
    apply_static()
