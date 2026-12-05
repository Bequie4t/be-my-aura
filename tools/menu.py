#!/usr/bin/env python3
"""BE MY AURA 공통 머리: 로딩 화면 + 상단 바 + 전체 화면 목록 메뉴 (2026-12-05, 2차).
무드: 표본 보관실(Specimen Archive). 창백한 청백색 바탕, Anton 대문자, Instrument Serif 기울임,
카탈로그 번호(모노), 네모 표본 액자, 재단선(+) 표시.
메뉴 이름은 한국어 화면에서도 영어로 둡니다.
build.py 가 작업 페이지를 만들 때 쓰고, 직접 실행하면 손으로 쓴 페이지(index/about/commissions/connection)를 갱신합니다.
"""
import os, re, json, html as _h

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_W = json.load(open(os.path.join(ROOT, 'data', 'works.json'), encoding='utf-8'))['works']
N_WORKS = len(_W)

FONT_LINKS = '''<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300&family=Hahmlet:wght@300;600&family=Geist+Mono:wght@400;500&display=swap">'''

# (파일, 메뉴 이름, 메뉴 설명, 숫자, 벽감 사진, 사진 설명, 상단 바 제목)
PAGES = [
    ('index.html', 'Index', 'The archive, from the beginning', None, 'assets/san-veil.webp', 'SAN · VEILED', 'Specimen Archive'),
    ('work.html', 'Work', 'Selected specimens', N_WORKS, 'assets/work-bma-still.webp', 'SPEC-009 · BE MY AURA', f'Work — {N_WORKS:02d} specimens'),
    ('about.html', 'About', 'Lee Sanhee, designer', None, 'assets/sanhee-face-sm.webp', 'SPEC-000 · LEE SANHEE', 'About — Lee Sanhee'),
    ('commissions.html', 'Commissions', 'Web & brand, made to order', 3, 'assets/work-window.webp', 'SPEC-002 · WINDOW & SASH', 'Commissions — open'),
    ('connection.html', 'Connection', 'Hiring & collaboration', None, 'assets/hee-crown.webp', 'HEE · CROWNED', 'Connection — open to work'),
]
ROMAN = ['0', 'I', 'II', 'III', 'IV']
SIDE = [  # 메뉴 아래 작은 링크: (주소, 이름)
    ('Lee-Sanhee-Portfolio-2026.pdf', 'Portfolio PDF · KO'),
    ('Lee-Sanhee-Portfolio-2026-EN.pdf', 'Portfolio PDF · EN'),
    ('https://auraseoul.kr', 'AURA SEOUL Studio'),
]
NEXT = {'index.html': 'work.html', 'work.html': 'about.html', 'about.html': 'commissions.html',
        'commissions.html': 'connection.html', 'connection.html': 'work.html'}

# 로딩 화면: 같은 탭에서 처음 열 때 한 번만. 스크립트가 없거나 움직임 줄이기를 켠 사람에게는 나오지 않습니다.
LOADER_FLAG = '<script id="bmLoaderFlag">try{if(!sessionStorage.getItem("bma-seen")&&!matchMedia("(prefers-reduced-motion: reduce)").matches){document.documentElement.classList.add("bm-loading");window.__bmT0=Date.now();setTimeout(function(){document.documentElement.classList.remove("bm-loading")},9000)}}catch(e){}</script>'


def head_links(up):
    return f'{LOADER_FLAG}\n{FONT_LINKS}\n<link rel="icon" href="{up}assets/favicon.png">\n<link rel="stylesheet" href="{up}assets/menu.css">'


STUDIO_MARK = '<!--studio-->'


def studio(up):
    return (f'{STUDIO_MARK}<a class="foot-studio" href="{up}commissions.html" aria-label="AURA SEOUL web studio">'
            f'<img src="{up}assets/symbol-sm.webp" alt="" width="43" height="60" loading="lazy" decoding="async">'
            f'<span><img src="{up}assets/wordmark.webp" alt="AURA SEOUL" width="180" height="35" loading="lazy" decoding="async"><small>Web studio · Daejeon</small></span></a>')


def loader(up=''):
    names = '|'.join(f"{w['no']} · {w['title']}" for w in _W)
    return (f'<div class="bm-loader" id="bmLoader" aria-hidden="true" data-names="{_h.escape(names, quote=True)}">'
            '<span class="ld-glow"></span><span class="ld-sym"><img src="__UP__assets/symbol.webp" alt="" width="401" height="560" decoding="async" fetchpriority="high"><img class="fill" id="bmLdLine" src="__UP__assets/symbol.webp" alt="" width="401" height="560" decoding="async"></span>'
            '<div class="ld-title"><span class="a">Be my</span> <em class="b">Aura</em></div>'
            '<p class="ld-sub">Specimen Archive of Lee Sanhee</p>'
            '<div class="ld-bot"><span class="ld-num" id="bmLdNum">000</span><span class="ld-spec" id="bmLdSpec">SPEC-000 · BE MY AURA</span></div></div>\n').replace('__UP__', up)


def bar(up, cur, here=None):
    me = next((p for p in PAGES if p[0] == cur), None)
    here = here or (me[6] if me else 'Specimen Archive')
    rows, imgs = '', ''
    for k, (f, name, desc, n, im, cap, _) in enumerate(PAGES):
        cur_attr = ' aria-current="page"' if f == cur else ''
        cnt = f'<span class="c">{n:02d}</span>' if n else '<span class="c"></span>'
        rows += (f'<li><a href="{up}{f}"{cur_attr} data-k="{k}"><span class="n">{ROMAN[k]}</span>'
                 f'<span class="w">{name}</span><em>{desc}</em>{cnt}</a></li>')
        imgs += f'<img data-src="{up}{im}" alt="" data-k="{k}" data-cap="{_h.escape(cap, quote=True)}" decoding="async"{" class=on" if f == cur or (k == 0 and not me) else ""}>'
    side = ''.join(f'<a href="{h if h.startswith("http") else up + h}"' + (' target="_blank" rel="noopener"' if h.startswith('http') else '') + (' target="_blank" rel="noopener"' if h.endswith('.pdf') else '') + f'>{name} ↗</a>' for h, name in SIDE)
    lang = '<button class="lang" type="button" aria-label="KO EN"><span data-l="ko">KO</span><span data-l="en">EN</span></button>'
    cap0 = next((p[5] for p in PAGES if p[0] == cur), PAGES[0][5])
    return loader(up) + f'''<header class="bm-bar" id="bmBar">
  <a class="bm-brand" href="{up}index.html" aria-label="BE MY AURA home"><img src="{up}assets/symbol-sm.webp" alt="" width="17" height="24" decoding="async"><span>BE MY AURA</span><em>Archive 026</em></a>
  <span class="bm-here">{here}</span>
  <button class="bm-menu-btn" type="button" aria-expanded="false" aria-controls="bmMenu"><span class="x" aria-hidden="true"></span><span class="t o">Index</span><span class="t c">Close</span></button>
</header>
<div class="bm-menu" id="bmMenu" aria-hidden="true">
  <div class="bm-menu-in">
    <nav class="bm-list" aria-label="Menu"><span class="bm-k">Contents</span><ol>{rows}</ol></nav>
    <figure class="bm-niche" aria-hidden="true"><div class="arch">{imgs}</div><figcaption>{cap0}</figcaption></figure>
  </div>
  <div class="bm-menu-foot"><span class="links">{side}<a href="{up}connection.html">Email</a></span><span class="bm-lang"><a class="bm-studio" href="{up}commissions.html"><img data-src="{up}assets/wordmark.webp" alt="AURA SEOUL" width="120" height="23"></a>{lang}</span></div>
</div>
'''


def next_link(up, cur):
    nf = NEXT.get(cur)
    if not nf: return ''
    k, n = next((k, p) for k, p in enumerate(PAGES) if p[0] == nf)
    return f'''<a class="bm-next" href="{up}{nf}"><span class="k">Next — {ROMAN[k]}</span><span class="t">{n[1]}</span><em>{n[2]}</em></a>
'''


def script(up):
    return f'<script src="{up}assets/menu.js"></script>\n'


def apply_static(root=ROOT):
    for f in ['index.html', 'about.html', 'commissions.html', 'connection.html']:
        p = os.path.join(root, f); H = open(p, encoding='utf-8').read()
        if 'id="bmBar"' in H:
            H = re.sub(r'(?:<div class="bm-loader".*?</div>\n)?<header class="bm-bar" id="bmBar">.*?<div class="bm-menu" id="bmMenu".*?\n</div>\n', lambda m: bar('', f), H, count=1, flags=re.S)
            H = re.sub(r'<a class="bm-next" href="[^"]*">.*?</a>\n', lambda m: next_link('', f), H, count=1, flags=re.S)
            H = re.sub(r'<script id="bmLoaderFlag">.*?</script>\n', '', H, flags=re.S)
            H = re.sub(r'<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus[^\n]*\n.*?<link rel="stylesheet" href="assets/menu.css">', lambda m: head_links(''), H, count=1, flags=re.S)
        else:
            H = re.sub(r'<header class="nav wrap"[^>]*>.*?</header>\n?', '', H, count=1, flags=re.S)
            H = re.sub(r'\n?\s*<nav class="label" aria-label="주 메뉴">.*?</nav>', '', H, count=1, flags=re.S)
            H = H.replace('</head>', head_links('') + '\n</head>', 1)
            H = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + '\n' + bar('', f), H, count=1)
            H = H.replace('<footer class="foot wrap">', next_link('', f) + '<footer class="foot wrap">', 1)
            H = H.replace('<script src="assets/lang.js"></script>', script('') + '<script src="assets/lang.js"></script>', 1)
        H = re.sub(r'\n *<!--studio-->.*?</a>(?=\n</footer>)', '', H, flags=re.S)
        H = H.replace('  <div style="display:grid; gap:6px; justify-items:end;"><div class="code" aria-hidden="true"></div><span class="meta">0713 2026 0026</span></div>\n', '', 1)
        H = H.replace('\n</footer>', '\n  ' + studio('') + '\n</footer>', 1)
        H = re.sub(r'<link rel="icon" href="data:image/svg\+xml[^"]*">\n?', '', H)
        open(p, 'w', encoding='utf-8').write(H)
        print('menu:', f)


if __name__ == '__main__':
    apply_static()
