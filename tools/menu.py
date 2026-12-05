#!/usr/bin/env python3
"""BE MY AURA 상단 바 + 전체 화면 메뉴 마크업 (2026-12-05).
메뉴 이름은 한국어 화면에서도 영어로 둡니다.
build.py 가 작업 페이지를 만들 때 쓰고, 직접 실행하면 손으로 쓴 페이지(index/about/commissions/connection)에 적용합니다.
"""
import os, re

FONT_LINKS = '''<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500&family=Instrument+Serif:ital@0;1&display=swap">'''

PAGES = [  # (번호, 파일, 이름, 설명, 미리보기 이미지, 캡션)
    ('00', 'index.html', 'Index', 'Specimen archive', 'assets/work-bma.webp', 'SPEC-010 · BE MY AURA'),
    ('01', 'work.html', 'Work', 'Selected works 01—10', 'assets/work-aura.webp', 'SPEC-008 · AURA SEOUL'),
    ('02', 'about.html', 'About', 'Lee Sanhee · Résumé', 'assets/sanhee-face.jpg', 'SPEC-000 · LEE SANHEE'),
    ('03', 'commissions.html', 'Commissions', 'Web & brand projects', 'assets/work-window.webp', 'SPEC-002 · WINDOW & SASH'),
    ('04', 'connection.html', 'Connection', 'Hiring & collaboration', 'assets/san-veil.webp', 'AURA SEOUL · SAN'),
]
NEXT = {'index.html': 'work.html', 'work.html': 'about.html', 'about.html': 'commissions.html',
        'commissions.html': 'connection.html', 'connection.html': 'work.html'}


def head_links(up):
    return f'{FONT_LINKS}\n<link rel="stylesheet" href="{up}assets/menu.css">'


def bar(up, cur, here=None):
    me = next((p for p in PAGES if p[1] == cur), PAGES[0])
    here = here or f'<b>({me[0]})</b> {me[2]}'
    items, imgs = '', ''
    for n, f, name, desc, src, cap in PAGES:
        cur_attr = ' aria-current="page"' if f == cur else ''
        items += (f'<li><a href="{up}{f}"{cur_attr} data-peek="{n}" data-cap="{cap}">'
                  f'<em>{n}</em><b>{name}</b><small>{desc}</small></a></li>')
        imgs += f'<img src="{up}{src}" alt="" data-k="{n}" loading="lazy" decoding="async"{" class=on" if f == cur else ""}>'
    lang = '<button class="lang" type="button" aria-label="KO EN"><span data-l="ko">KO</span><span data-l="en">EN</span></button>'
    return f'''<header class="bm-bar" id="bmBar">
  <a class="bm-brand" href="{up}index.html"><i></i>BE MY AURA</a>
  <span class="bm-here">{here}</span>
  <div class="bm-right">{lang}<button class="bm-menu-btn" type="button" aria-expanded="false" aria-controls="bmMenu"><span class="bm-t"><span>Menu</span><span>Close</span></span><span class="bm-lines" aria-hidden="true"></span></button></div>
</header>
<div class="bm-menu" id="bmMenu" aria-hidden="true">
  <nav aria-label="Menu"><ol>{items}</ol></nav>
  <div class="bm-peek" aria-hidden="true" data-cap="{me[5]}"><span class="bm-frame"></span>{imgs}</div>
  <div class="bm-menu-foot"><span>Lee Sanhee — Brand &amp; Visual Designer · Daejeon, KR</span><span class="links"><a href="mailto:alonewd0@gmail.com">Email ↗</a><a href="https://www.linkedin.com/in/sanhee-lee/" target="_blank" rel="noopener">LinkedIn ↗</a><a href="https://www.behance.net/onewo1" target="_blank" rel="noopener">Behance ↗</a></span><span class="lang-m">{lang}</span></div>
</div>
'''


def next_link(up, cur):
    nf = NEXT.get(cur)
    if not nf: return ''
    n = next(p for p in PAGES if p[1] == nf)
    return f'''<a class="bm-next" href="{up}{nf}"><span class="k">Next — ({n[0]}) {n[3]}</span><span class="t">{n[2]}<i>→</i></span></a>
'''


def script(up):
    return f'<script src="{up}assets/menu.js"></script>\n'


def apply_static(root):
    for f in ['index.html', 'about.html', 'commissions.html', 'connection.html']:
        p = os.path.join(root, f); H = open(p, encoding='utf-8').read()
        if 'id="bmBar"' in H: continue
        # 예전 메뉴 제거
        H = re.sub(r'<header class="nav wrap"[^>]*>.*?</header>\n?', '', H, count=1, flags=re.S)
        H = re.sub(r'\n?\s*<nav class="label" aria-label="주 메뉴">.*?</nav>', '', H, count=1, flags=re.S)
        H = H.replace('</head>', head_links('') + '\n</head>', 1)
        H = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + '\n' + bar('', f), H, count=1)
        H = H.replace('<footer class="foot wrap">', next_link('', f) + '<footer class="foot wrap">', 1)
        H = H.replace('<script src="assets/lang.js"></script>', script('') + '<script src="assets/lang.js"></script>', 1)
        open(p, 'w', encoding='utf-8').write(H)
        print('menu applied:', f)


if __name__ == '__main__':
    apply_static(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
