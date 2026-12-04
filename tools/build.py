#!/usr/bin/env python3
"""BE MY AURA 작업 페이지 생성기.
data/works.json 을 읽어 work.html(목록)과 work/<slug>.html(작업별 상세)을 만듭니다.
작업을 고치거나 더하려면 data/works.json 만 고치고:  python3 tools/build.py
"""
import json, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, 'data', 'works.json'), encoding='utf-8'))
W, UI = D['works'], D['ui']
SITE = 'https://portfolio.auraseoul.kr'
APPLY = 'https://auraseoul.kr/apply'
UI.update({
  'back': {'ko': '← 전체 작업', 'en': '← All works'},
  'year': {'ko': '연도', 'en': 'Year'},
  'result': {'ko': '결과 화면', 'en': 'Result'},
  'cta': {'ko': '이런 작업 의뢰하기 →', 'en': 'Commission work like this →'},
})

def e(s): return html.escape(str(s), quote=True)
def t(v, l='ko'): return v if isinstance(v, str) else (v or {}).get(l, (v or {}).get('ko', ''))
def bi(v, tag='span', cls=''):
    """한국어로 쓰고, EN 전환용 글을 data 속성에 담습니다."""
    ko, en = t(v, 'ko'), t(v, 'en')
    c = f' class="{cls}"' if cls else ''
    if ko == en: return f'<{tag}{c}>{e(ko)}</{tag}>'
    return f'<{tag}{c} data-ko="{e(e(ko))}" data-en="{e(e(en))}">{e(ko)}</{tag}>'

def group(w):
    n = t(w['nature'])
    if '클라이언트' in n: return 'client'
    if '데모' in n or '프로토타입' in n: return 'demo'
    return 'own'
GROUP = {'client': {'ko': '클라이언트', 'en': 'Client'}, 'own': {'ko': '자체', 'en': 'Own'}, 'demo': {'ko': '데모', 'en': 'Demo'}}

ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%230D1114'/%3E%3Ccircle cx='16' cy='16' r='5' fill='%23C8261B'/%3E%3C/svg%3E"
FONTS = 'https://fonts.googleapis.com/css2?family=Anton&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+KR:wght@400;600&family=Instrument+Serif:ital@0;1&display=swap'

def head(title, desc, path, img, up):
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#E6EBEE">
<meta property="og:type" content="website">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:image" content="{SITE}/{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}/{path}">
<link rel="icon" href="{ICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="{FONTS}" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="{FONTS}"></noscript>
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body class="page">
'''

def nav(up, cur):
    items = [('work.html', {'ko': '작업', 'en': 'Work'}), ('about.html', {'ko': '소개', 'en': 'About'}),
             ('commissions.html', {'ko': '의뢰', 'en': 'Commission'}), ('connection.html', {'ko': '연락', 'en': 'Contact'})]
    links = ''.join(f'<a href="{up}{h}"{" aria-current=\"page\"" if h == cur else ""}>{bi(l)}</a>' for h, l in items)
    return f'''<header class="nav wrap">
  <a class="brand label" href="{up}index.html"><i></i>BE MY AURA</a>
  <nav class="label" aria-label="주 메뉴" data-ko-label="주 메뉴" data-en-label="Main">{links}<button class="lang" type="button" aria-label="언어 바꾸기 / Switch language"><span data-l="ko">KO</span><span data-l="en">EN</span></button></nav>
</header>
'''

def foot(up):
    return f'''<footer class="foot wrap">
  <div style="display:grid; gap:6px;"><span class="label">BE MY AURA</span><span class="meta">{bi({'ko': '이산희의 작업 표본 기록 · 2026', 'en': 'A specimen archive by Lee Sanhee · 2026'})}</span></div>
  <div style="display:grid; gap:6px; justify-items:end;"><div class="code" aria-hidden="true"></div><span class="meta">0713 2026 0026</span></div>
</footer>
<script src="{up}assets/lang.js"></script>
</body>
</html>
'''

def img(src, alt, up, cls='', lazy=True):
    return f'<img src="{up}{src}" alt="{e(alt)}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{" loading=\"lazy\"" if lazy else " fetchpriority=\"high\""} decoding="async">'

def cover(w, up, lazy=True):
    c = [x for x in w['cover'] if x.get('src')]
    if not c: return ''
    x = c[0]
    cls = ' '.join(k for k in (['fit'] if x.get('fit') else []) + (['keep'] if x.get('keep') else []))
    return img(x['src'], w['title'], up, cls, lazy)

def commission(up):
    return f'''<section class="commission" aria-labelledby="cm-t">
  <div><p class="meta" id="cm-t">{bi({'ko': '의뢰', 'en': 'Commission'})}</p>
  <p class="big">{bi({'ko': '원페이지 · 기업 홈페이지 · 관리 기능이 있는 사이트를 만듭니다.', 'en': 'One-page sites, company websites and sites with an admin.'})}</p>
  <p class="muted">{bi({'ko': '가격과 진행 방식은 AURA SEOUL 사이트에 있습니다.', 'en': 'Prices and process are on the AURA SEOUL site.'})}</p></div>
  <a class="btn solid" href="{APPLY}" target="_blank" rel="noopener">{bi({'ko': 'auraseoul.kr에서 상담 신청 →', 'en': 'Request a consultation →'})}</a>
</section>
'''

# ---------- 목록 ----------
def index_page():
    up = ''
    cards = ''
    for k, w in enumerate(W):
        g = group(w)
        cards += f'''
    <a class="card" href="work/{w['slug']}.html" data-g="{g}">
      <div class="cover"><span class="corner sig">{w['no']}</span>{cover(w, up, lazy=k > 1)}</div>
      <div class="row"><span class="meta sig">{w['no']}</span>{bi(w['cls'], cls='meta')}</div>
      <h2 class="serif">{e(w['title'])}</h2>
      {bi(w['summary'], 'p')}
      <div class="tags">{bi(w['nature'])}<span>{e(w['year'])}</span></div>
    </a>'''
    filt = ''.join(f'<button type="button" data-f="{k}" aria-pressed="{str(k == "all").lower()}">{bi(v)}</button>'
                   for k, v in [('all', {'ko': '전체', 'en': 'All'})] + list(GROUP.items()))
    old = json.dumps({w['id']: w['slug'] for w in W})
    return head('작업 · BE MY AURA', '이산희의 작업 10개: 클라이언트 웹 작업, 2027 연하장, 404 BLUE, AURA SEOUL, AFTERIMAGE, BE MY AURA.', 'work.html', 'assets/og.jpg', up) + nav(up, 'work.html') + f'''
<main class="wrap">
  <div class="page-head">
    <span class="meta">{bi({'ko': '작업 기록 · 표본 01—10', 'en': 'Archive · Specimens 01—10'})}</span>
    <div class="row">
      <h1 class="display">Selected<br>Works</h1>
      {bi({'ko': '모두 직접 기획하고 만든 작업입니다. 작업마다 목표, 과정, 버린 시안, 결과를 기록했습니다. 클라이언트 작업은 업체명과 가격을 흐리게 가렸습니다.', 'en': 'Every piece here was planned and built by me, each recorded with its aim, process, the directions left behind and the result. Client names and prices are blurred.'}, 'p', 'lead muted')}
    </div>
  </div>
  <div class="filters" role="group" aria-label="작업 종류">{filt}</div>
  <div class="cards" id="cards">{cards}
  </div>
  {commission(up)}
</main>
<script>
/* 예전 주소(work.html#spec-005)로 들어오면 새 상세 페이지로 */
(function () {{ var m = {old}; var h = location.hash.slice(1); if (m[h]) location.replace('work/' + m[h] + '.html'); }})();
/* 종류별 보기 */
document.querySelectorAll('.filters button').forEach(function (b) {{ b.addEventListener('click', function () {{
  var f = b.dataset.f;
  document.querySelectorAll('.filters button').forEach(function (x) {{ x.setAttribute('aria-pressed', String(x === b)); }});
  document.querySelectorAll('#cards .card').forEach(function (c) {{ c.hidden = f !== 'all' && c.dataset.g !== f; }});
}}); }});
</script>
''' + foot(up)

# ---------- 상세 ----------
def detail_page(i):
    w = W[i]; up = '../'
    prev, nxt = W[(i - 1) % len(W)], W[(i + 1) % len(W)]
    def lst(v, cls):
        ko, en = t(v, 'ko') or [], t(v, 'en') or []
        return f'<ol class="{cls}">' + ''.join(f'<li>{bi({"ko": a, "en": en[k] if k < len(en) else a})}</li>' for k, a in enumerate(ko)) + '</ol>'
    rows = [(UI['role'], bi(w['role'])), (UI['year'], e(w['year'])), (UI['nature'], bi(w['nature'])), (UI['tools'], e(w['tools']))]
    if w.get('status'): rows.append((UI['status'], bi(w['status'])))
    spec = ''.join(f'<div><dt>{bi(a)}</dt><dd>{b}</dd></div>' for a, b in rows)
    dropped = t(w.get('dropped'), 'ko') or []
    links = ''.join(f'<a class="btn" href="{e(up + l["href"] if not l["href"].startswith("http") else l["href"])}"{" target=\"_blank\" rel=\"noopener\"" if l["href"].startswith("http") else ""}>{bi(l["label"])} ↗</a>' for l in w.get('links', []))
    gal = [g for g in w['gallery'] if g.get('src')]
    first = gal[0] if gal else None
    hero = (f'<figure class="case-fig"><div class="frame night">{img(first["src"], t(first["cap"]), up, "fit" if first.get("fit") else "", lazy=False)}</div>'
            f'<figcaption><span class="meta">{w["no"]} · VIEW 01</span>{bi(first["cap"], cls="meta")}</figcaption></figure>') if first else ''
    rest = gal[1:]
    blocks = [
        (UI['goal'], bi(w['goal'], 'p')),
        (UI['concept'], bi(w['concept'], 'p')),
        (UI['process'], lst(w['process'], 'steps grid')),
    ]
    if dropped: blocks.append((UI['dropped'], lst(w['dropped'], 'dropped')))
    if rest or links:
        g = ''.join(f'<figure><div class="g">{img(x["src"], t(x["cap"]), up, "fit" if x.get("fit") else "")}</div><figcaption class="meta">{bi(x["cap"])}</figcaption></figure>' for k, x in enumerate(rest))
        blocks.append((UI['result'], (f'<div class="gallery wide">{g}</div>' if g else '') + (f'<div class="links">{links}</div>' if links else '')))
    B = ''.join(f'<section class="block"><h2 class="label">{k + 1:02d} {bi(h)}</h2><div class="body">{body}</div></section>' for k, (h, body) in enumerate(blocks))
    title = f"{w['title']} · BE MY AURA"
    desc = t(w['summary'])[:150]
    og = (first or w['cover'][0])['src']
    return head(title, desc, f"work/{w['slug']}.html", og, up) + nav(up, 'work.html') + f'''
<main class="wrap case">
  <nav class="crumbs label" aria-label="작업 위치"><a href="{up}work.html">{bi(UI['back'])}</a><span class="meta"><b class="sig">{w['no']}</b> / {len(W):03d}</span></nav>
  <header class="case-head">
    <div>
      <span class="meta sig">{w['no']} · {bi(w['cls'])}</span>
      <h1 class="serif">{e(w['title'])}</h1>
      {bi(w['summary'], 'p', 'lead')}
    </div>
    <dl class="spec">{spec}</dl>
  </header>
  {hero}
  <div class="blocks">{B}</div>
  <nav class="pager" aria-label="다른 작업">
    <a href="{prev['slug']}.html"><span class="meta">← {prev['no']}</span><span class="serif">{e(prev['title'])}</span></a>
    <a class="btn solid cta" href="{APPLY}" target="_blank" rel="noopener">{bi(UI['cta'])}</a>
    <a href="{nxt['slug']}.html"><span class="meta">{nxt['no']} →</span><span class="serif">{e(nxt['title'])}</span></a>
  </nav>
</main>
''' + foot(up)

os.makedirs(os.path.join(ROOT, 'work'), exist_ok=True)
open(os.path.join(ROOT, 'work.html'), 'w', encoding='utf-8').write(index_page())
for i, w in enumerate(W):
    open(os.path.join(ROOT, 'work', w['slug'] + '.html'), 'w', encoding='utf-8').write(detail_page(i))
# 홈(index.html)의 작업 목록도 같은 데이터로
ip = os.path.join(ROOT, 'index.html'); H = open(ip, encoding='utf-8').read()
a = H.index('<ol class="spec-list">'); b = H.index('</ol>', a) + 5
rows = ''.join(f'\n      <li><a href="work/{w["slug"]}.html" data-img="{w["cover"][0]["src"]}"><span class="meta sig">{w["no"]}</span><span class="serif t">{e(w["title"])}</span>{bi(w["cls"], cls="meta c")}<span class="arrow" aria-hidden="true">→</span></a></li>' for w in W)
open(ip, 'w', encoding='utf-8').write(H[:a] + '<ol class="spec-list">' + rows + '\n    </ol>' + H[b:])
print('built work.html +', len(W), 'detail pages')
