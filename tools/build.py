#!/usr/bin/env python3
"""BE MY AURA 작업 페이지 생성기.
data/works.json 을 읽어 work.html(목록)과 work/<slug>.html(작업별 상세)을 만듭니다.
작업을 고치거나 더하려면 data/works.json 만 고치고:  python3 tools/build.py
"""
import json, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import menu as M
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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="{FONTS}" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="{FONTS}"></noscript>
<link rel="stylesheet" href="{up}assets/site.css">
{M.head_links(up)}
</head>
<body class="page">
'''

def nav(up, cur, here=None):
    return M.bar(up, cur, here)

def foot(up):
    return f'''<footer class="foot wrap">
  <div style="display:grid; gap:6px;"><span class="label">BE MY AURA</span><span class="meta">{bi({'ko': '이산희의 작업 표본 기록 · 2026', 'en': 'A specimen archive by Lee Sanhee · 2026'})}</span></div>
  {M.studio(up)}
</footer>
{M.script(up)}<script src="{up}assets/lang.js"></script>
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
    src = x['src']; still = src.rsplit('.', 1)[0] + '-still.webp'
    if os.path.exists(os.path.join(ROOT, still)):  # 움직이는 표지: 평소엔 정지 컷, 손을 올릴 때만 재생 (렉 줄이기)
        c = f' class="{cls}"' if cls else ''
        return f'<img src="{up}{still}" data-anim="{up}{src}" alt="{e(w["title"])}"{c}{" loading=\"lazy\"" if lazy else ""} decoding="async">'
    return img(src, w['title'], up, cls, lazy)

def commission(up):
    return f'''<section class="commission" aria-labelledby="cm-t">
  <div><p class="meta" id="cm-t">{bi({'ko': '의뢰', 'en': 'Commission'})}</p>
  <p class="big">{bi({'ko': '원페이지 · 기업 홈페이지 · 관리 기능이 있는 사이트를 만듭니다.', 'en': 'One-page sites, company websites and sites with an admin.'})}</p>
  <p class="muted">{bi({'ko': '가격과 진행 방식은 AURA SEOUL 사이트에 있습니다.', 'en': 'Prices and process are on the AURA SEOUL site.'})}</p></div>
  <a class="btn solid" href="{APPLY}" target="_blank" rel="noopener">{bi({'ko': 'auraseoul.kr에서 상담 신청 →', 'en': 'Request a consultation →'})}</a>
</section>
'''

# ---------- 정사각 타일 (목록·메인 공용) ----------
def tile(w, up, lazy=True):
    return (f'<a class="px-tile px-in" href="{up}work/{w["slug"]}.html" data-k="{group(w)}"><span class="arch">{cover(w, up, lazy)}<span class="go">Open specimen</span></span>'
            f'<span class="lab"><span class="no">{w["no"]}</span><strong>{e(w["title"])}</strong><span class="yr">{e(w["year"])}</span>{bi(w["cls"], "small")}</span></a>')

# ---------- 목록 ----------
def index_page():
    up = ''
    N = len(W)
    tiles = ''.join('\n      ' + tile(w, up, lazy=k > 2) for k, w in enumerate(W))
    cnt = {g: sum(1 for w in W if group(w) == g) for g in GROUP}
    filt = f'<button type="button" data-f="all" aria-pressed="true">All<sup>{N:02d}</sup></button>' + ''.join(
        f'<button type="button" data-f="{k}" aria-pressed="false">{e(t(v, "en"))}<sup>{cnt[k]:02d}</sup></button>' for k, v in GROUP.items() if cnt[k])
    old = json.dumps({w['id']: w['slug'] for w in W})
    note = bi({'ko': f'모두 직접 기획하고 만든 작업 {N}개입니다. 작업마다 목표, 과정, 버린 시안, 결과를 기록했습니다. 클라이언트 작업은 업체명과 가격을 흐리게 가렸습니다.',
               'en': f'{N} pieces, each planned and built by me and recorded with its aim, process, the directions left behind and the result. Client names and prices are blurred.'}, 'p', 'note')
    return head('작업 · BE MY AURA', f'이산희의 작업 {N}개: 클라이언트 웹 작업, 2027 연하장, 404 BLUE, AURA SEOUL, AFTERIMAGE, BE MY AURA.', 'work.html', 'assets/og.jpg', up) + nav(up, 'work.html') + f"""
<main>
  <section class="px-work" aria-label="Selected works">
    <header class="px-work-head">
      <h1><em>Selected</em>Specimens</h1>
      {note}
    </header>
    <div class="px-filter" role="group" aria-label="Filter">{filt}</div>
    <div class="px-tiles">{tiles}
    </div>
  </section>
  <section class="px-statement px-in">
    <span class="k"><b>&#9679;</b> COMMISSION</span>
    {bi({'ko': '원페이지, 기업 홈페이지, 관리 기능이 있는 사이트를 만듭니다.', 'en': 'One-page sites, company websites and sites with an admin.'}, 'p', 'h')}
    {bi({'ko': '가격과 진행 방식은 AURA SEOUL 사이트에 있습니다.', 'en': 'Prices and process are on the AURA SEOUL site.'}, 'p')}
    <div class="px-links"><a class="px-btn red" href="{APPLY}" target="_blank" rel="noopener">{bi({'ko': 'auraseoul.kr에서 상담 신청', 'en': 'Request a consultation'})} ↗</a></div>
  </section>
</main>
<script>
/* 예전 주소(work.html#spec-005)로 들어오면 새 상세 페이지로 */
(function () {{ var m = {old}; var h = location.hash.slice(1); if (m[h]) location.replace('work/' + m[h] + '.html'); }})();
</script>
""" + M.next_link(up, 'work.html') + foot(up)

# ---------- 상세 ----------
EN_SUB = {'goal': 'Objective', 'concept': 'Concept', 'process': 'Process', 'dropped': 'Left behind'}
def detail_page(i):
    w = W[i]; up = '../'
    prev, nxt = W[(i - 1) % len(W)], W[(i + 1) % len(W)]
    def lst(v):
        ko, en = t(v, 'ko') or [], t(v, 'en') or []
        return '<ol>' + ''.join(f'<li>{bi({"ko": a, "en": en[k] if k < len(en) else a})}</li>' for k, a in enumerate(ko)) + '</ol>'
    rows = [(UI['role'], bi(w['role'])), (UI['year'], e(w['year'])), (UI['nature'], bi(w['nature'])), (UI['tools'], e(w['tools']))]
    if w.get('status'): rows.append((UI['status'], bi(w['status'])))
    spec = ''.join(f'<div><dt>{e(t(a, "en"))}</dt><dd>{b}</dd></div>' for a, b in rows)
    dropped = t(w.get('dropped'), 'ko') or []
    def ext(h): return h.startswith('http')
    links = ''.join(f'<a class="px-btn" href="{e(l["href"] if ext(l["href"]) else up + l["href"])}"' + (' target="_blank" rel="noopener"' if ext(l["href"]) else '') + f'>{bi(l["label"])} ↗</a>' for l in w.get('links', []))
    gal = [g for g in w['gallery'] if g.get('src')]
    first = gal[0] if gal else None
    hero = (f'<figure class="px-hero px-x">{img(first["src"], t(first["cap"]), up, "fit" if first.get("fit") else "", lazy=False)}'
            f'<figcaption><span>{w["no"]} · VIEW 01</span>{bi(first["cap"])}</figcaption></figure>') if first else ''
    rest = gal[1:]
    cells = [('goal', bi(w['goal'], 'p')), ('concept', bi(w['concept'], 'p')), ('process', lst(w['process']))]
    if dropped: cells.append(('dropped', lst(w['dropped'])))
    RN = ['I', 'II', 'III', 'IV', 'V']
    grid = ''.join(f'<section class="px-in"><h3><span class="r">{RN[n]}.</span>{bi(UI[k], "span", "ko")}<span class="en">{EN_SUB[k]}</span></h3><div>{body}</div></section>' for n, (k, body) in enumerate(cells))
    g = ''.join(f'<figure class="px-in px-x">{img(x["src"], t(x["cap"]), up, "fit" if x.get("fit") else "")}<figcaption><span>{w["no"]} · VIEW {k + 2:02d}</span>{bi(x["cap"])}</figcaption></figure>' for k, x in enumerate(rest))
    result = ''
    if g or links:
        result = (f'<div class="px-sec-title px-in"><span class="k">{w["no"]} · RESULT</span><h2>The result</h2></div>'
                  + (f'<div class="px-gal">{g}</div>' if g else '') + (f'<div class="px-links">{links}</div>' if links else ''))
    title = f"{w['title']} · BE MY AURA"
    desc = t(w['summary'])[:150]
    og = (first or w['cover'][0])['src']
    howto = '<h2>How it was made</h2>'
    return head(title, desc, f"work/{w['slug']}.html", og, up) + nav(up, 'work.html', f"Work / {w['no']}") + f"""
<main class="px-case">
  <header class="px-case-head">
    <a class="px-back" href="{up}work.html">← All works</a>
    <div><div class="px-k"><b>&#9679;</b> {w['no']} / {len(W):03d} · {bi(w['cls'])}</div>
    <h1>{e(w['title'])}</h1>
    {bi(w['summary'], 'p', 'lead')}</div>
    <dl class="px-spec">{spec}</dl>
  </header>
  {hero}
  <div class="px-sec-title px-in"><span class="k">{w['no']} · RECORD</span>{howto}</div>
  <div class="px-rec">{grid}</div>
  {result}
  <nav class="px-pager" aria-label="Other works">
    <a class="side" href="{prev['slug']}.html"><span class="meta">← {prev['no']}</span><strong>{e(prev['title'])}</strong></a>
    <a class="px-btn red" href="{APPLY}" target="_blank" rel="noopener">{bi(UI['cta'])}</a>
    <a class="side" href="{nxt['slug']}.html"><span class="meta">{nxt['no']} →</span><strong>{e(nxt['title'])}</strong></a>
  </nav>
</main>
""" + M.next_link(up, 'work.html') + foot(up)

os.makedirs(os.path.join(ROOT, 'work'), exist_ok=True)
open(os.path.join(ROOT, 'work.html'), 'w', encoding='utf-8').write(index_page())
for i, w in enumerate(W):
    open(os.path.join(ROOT, 'work', w['slug'] + '.html'), 'w', encoding='utf-8').write(detail_page(i))
# 홈(index.html)의 작업 목록도 같은 데이터로 (정사각 타일)
ip = os.path.join(ROOT, 'index.html'); H = open(ip, encoding='utf-8').read()
if '<!--tiles-->' in H:
    a = H.index('<!--tiles-->'); b = H.index('<!--/tiles-->') + len('<!--/tiles-->')
else:
    a = H.index('<ol class="spec-list">'); b = H.index('</ol>', a) + 5
rows = ''.join('\n      ' + tile(w, '', lazy=True) for w in W)
H = H[:a] + '<!--tiles--><div class="px-tiles home-tiles">' + rows + '\n    </div><!--/tiles-->' + H[b:]
H = H.replace('<span data-ko="작업 01—10" data-en="01—10">작업 01—10</span>', f'<span data-ko="작업 001—{len(W):03d}" data-en="001—{len(W):03d}">작업 001—{len(W):03d}</span>')
open(ip, 'w', encoding='utf-8').write(H)
print('built work.html +', len(W), 'detail pages')
