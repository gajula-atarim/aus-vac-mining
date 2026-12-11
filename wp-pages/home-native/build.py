# Home page rebuilt so that every text, photo and link that still lived in an
# HTML widget becomes a native Elementor widget (heading, text editor, image,
# button) inside flexbox containers. Everything that was already native is
# copied unchanged from live-tree.json (the live Home, post 36).
# Three parts stay HTML widgets because they are interactive code:
#   - the presentation slideshow (stage, thumbnails, lightbox + its script);
#     its eyebrow and title are now native headings around it
#   - the projects explorer (map, panel, timeline, cards, driven by ausvac-pages.js)
#   - the Australia map (iframe)
# Styling for the new widgets: home-native.css (classes prefixed hn-).
# Writes data.json.
import json, os, re, copy, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://ausvac-mining.wsdfy.com'
UP = SITE + '/wp-content/uploads/'
_n = [0]
def uid(tag):
    _n[0] += 1
    return hashlib.md5(('hn-%s-%d' % (tag, _n[0])).encode()).hexdigest()[:7]
def con(cls, kids, tag='div', **extra):
    s = {'content_width': 'full', 'css_classes': cls, 'html_tag': tag,
         'padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True},
         'flex_gap': {'column': '0', 'row': '0', 'unit': 'px', 'isLinked': True}}
    s.update(extra)
    return {'id': uid('c'), 'elType': 'container', 'isInner': True, 'settings': s, 'elements': kids}
def link(url, ext=False): return {'url': url, 'is_external': 'on' if ext else '', 'nofollow': ''}
def h(title, cls, tag='div', url=None):
    s = {'title': title, 'header_size': tag, '_css_classes': cls}
    if url: s['link'] = link(url)
    return {'id': uid('h'), 'elType': 'widget', 'widgetType': 'heading', 'settings': s, 'elements': []}
def txt(html, cls):
    return {'id': uid('t'), 'elType': 'widget', 'widgetType': 'text-editor',
            'settings': {'editor': html, '_css_classes': cls}, 'elements': []}
def img(url, alt, cls):
    return {'id': uid('i'), 'elType': 'widget', 'widgetType': 'image',
            'settings': {'image': {'id': '', 'url': url, 'alt': alt}, 'image_size': 'full', '_css_classes': cls}, 'elements': []}
def btn(text, url, cls):
    return {'id': uid('b'), 'elType': 'widget', 'widgetType': 'button',
            'settings': {'text': text, 'link': link(url), '_css_classes': cls}, 'elements': []}
def html(code, cls, title):
    return {'id': uid('x'), 'elType': 'widget', 'widgetType': 'html',
            'settings': {'html': code, '_css_classes': cls, '_title': title}, 'elements': []}
def old(k): return open(os.path.join(HERE, 'old-%s.html' % k), encoding='utf-8').read()

tree = json.load(open(os.path.join(HERE, 'live-tree.json')))
idx = {}
def index(els, parent):
    for e in els:
        idx[e['id']] = (e, parent)
        index(e.get('elements', []), e)
index(tree, None)
def replace(wid, new):
    """swap widget wid for one or more new elements, in place"""
    e, p = idx[wid]
    assert e.get('widgetType') == 'html', wid
    sib = p['elements']
    i = sib.index(e)
    sib[i:i + 1] = new if isinstance(new, list) else [new]

# ---------------------------------------------------------------- 1 hero + presentation (was one HTML widget)
S = old('avslidesh')
script = re.search(r'<script[^>]*>.*?</script>', S, re.S).group(0)
style = re.search(r'<style[^>]*>(.*?)</style>', S, re.S).group(1)
body = re.sub(r'<style.*?</style>|<script.*?</script>', '', S, flags=re.S)
# keep only the slideshow rules (.avs-*) inside the widget; hero/heading rules move to home-native.css
rules = re.findall(r'[^{}]+\{[^{}]*\}', re.sub(r'@media[^{]*\{((?:[^{}]*\{[^{}]*\})*)\s*\}', '', style))
keep = ' '.join(r.strip() for r in rules if r.strip().startswith('.avs'))
media = re.findall(r'(@media[^{]*)\{((?:[^{}]*\{[^{}]*\})*)\s*\}', style)
for q, inner in media:
    rr = [r.strip() for r in re.findall(r'[^{}]+\{[^{}]*\}', inner) if r.strip().startswith('.avs')]
    if rr: keep += ' %s{%s}' % (q.strip(), ' '.join(rr))
i0 = body.index('<div class="avs-stage"'); i1 = body.rindex('</section>')
stage = body[i0:i1]
# the stage/thumbs block closes the avp-in div before the lightbox; drop that stray </div>
lb = stage.index('<div class="avs-lb"')
pre, post = stage[:lb], stage[lb:]
assert pre.endswith('</div></div>'), pre[-40:]
stage = pre[:-6] + post
pres_html = stage + '<style>' + keep + '</style>' + script

g = lambda pat: re.search(pat, body, re.S).group(1)
hero = con('hn-hero', [
    con('hn-hero-copy', [
        h(g(r'class="avh-eb">(.*?)</div>'), 'hn-eb hn-eb--gold'),
        h(g(r'class="avh-h1">(.*?)</h1>'), 'hn-h1', 'h1'),
        txt('<p>' + g(r'class="avh-p">(.*?)</p>') + '</p>', 'hn-lead'),
        con('hn-btns', [
            btn('VIEW THE PRESENTATION &darr;', '#av-presentation', 'hn-b1'),
            btn('DOWNLOAD POWERPOINT', g(r'class="avh-b2" href="([^"]+)"'), 'hn-b2'),
        ]),
        h(g(r'class="avh-by">(.*?)</div>'), 'hn-by'),
    ]),
    img(g(r'class="avh-ph"><img src="([^"]+)"'), g(r'class="avh-ph"><img [^>]*alt="([^"]+)"'), 'hn-ph'),
    h(g(r'class="avh-cap">(.*?)</div>'), 'hn-cap'),
], tag='section')
pres = con('hn-pres', [
    con('hn-pres-in', [
        con('hn-pres-hd', [
            h(g(r'class="avp-eb">(.*?)</div>'), 'hn-eb hn-eb--green'),
            h(g(r'class="avp-h2">(.*?)</h2>'), 'hn-h2', 'h2'),
        ]),
        html(pres_html, 'hn-slides', 'Presentation slideshow (interactive)'),
    ]),
], tag='section', _element_id='av-presentation')
replace('avslidesh', [hero, pres])

# ---------------------------------------------------------------- 2 quote: chips + story
chips = re.findall(r'<span>(.*?)</span>', old('avqch'))
replace('avqch', con('hn-chips', [h(c, 'hn-chip') for c in chips]))
Q = old('avqtg')
story = re.search(r'<p class="av-story-body" hidden>(.*?)</p>', Q, re.S).group(1).strip()
replace('avqtg', [btn('READ THE FULL STORY', '#av-story', 'hn-story'),
                  txt('<p>' + story + '</p>', 'hn-story-body')])

# ---------------------------------------------------------------- 3 applications CTA (container is the link)
replace('avappch', h(re.search(r'<strong>(.*?)</strong>', old('avappch')).group(1), 'hn-apps-t'))
replace('avappcr', h('TALK TO US', 'hn-apps-r'))

# ---------------------------------------------------------------- 4 field proof
M = old('avprmt')
replace('avprmt', con('hn-proof-meta', [
    h(re.search(r'class="g">(.*?)</span>', M).group(1), 'hn-pm-g'),
    h(re.search(r'class="w">(.*?)</span>', M).group(1), 'hn-pm-w')]))
F = old('avprf')
replace('avprf', con('hn-proof-foot', [
    h(re.search(r'av-proof-badge">(.*?)</span>', F).group(1), 'hn-pf-badge'),
    h(re.search(r'av-proof-cap">(.*?)</span>', F).group(1), 'hn-pf-cap')]))
for n in range(1, 5):
    R = old('av-stat-%dr' % n)
    replace('av-stat-%dr' % n, con('hn-stat-row', [
        h(re.search(r'av-stat-v">(.*?)</strong>', R).group(1), 'hn-stat-v'),
        h(re.search(r'av-stat-u">(.*?)</span>', R).group(1), 'hn-stat-u')]))

# ---------------------------------------------------------------- 5 areas + facts
areas = re.findall(r'<span>(.*?)</span>', old('avarl'))
replace('avarl', con('hn-areas', [h(a, 'hn-area') for a in areas]))
L = old('avfm')
photo = re.search(r'--av-mask-photo:url\(([^)]+)\)', L).group(1)
replace('avfm', con('hn-logo-mask', [], background_background='classic',
                    background_image={'id': '', 'url': photo}, background_position='center center',
                    background_size='cover', background_repeat='no-repeat'))
for n in range(1, 4):
    R = old('av-fact-%dr' % n)
    replace('av-fact-%dr' % n, con('hn-fact-row', [
        h(re.search(r'av-fact-b">(.*?)</strong>', R).group(1), 'hn-fact-b'),
        h(re.search(r'av-fact-u">(.*?)</span>', R).group(1), 'hn-fact-u')]))

# ---------------------------------------------------------------- 6 CTA phone + email
C = old('avctap')
ph = re.search(r'id="av-cta-phone" href="([^"]+)">(.*?)</a>', C)
em = re.search(r'id="av-cta-email" href="([^"]+)">(.*?)</a>', C)
replace('avctap', con('hn-cta-lines', [h(ph.group(2), 'hn-cta-phone', url=ph.group(1)),
                                    h(em.group(2), 'hn-cta-email', url=em.group(1))]))

# ---------------------------------------------------------------- entrance animations
# Home used ausvac-home.js for its scroll-in motion: .av-reveal / .av-reveal-img
# markers, plus the cards it tagged itself by id (av-step-1, av-app-2, ...).
# All of them become Elementor Entrance Animations (editable per element);
# hn-anim on each section scopes the motion tuning in home-native.css.
import sys
sys.path.insert(0, os.path.join(HERE, '..', 'tools')); import elementor_anim
CARD = re.compile(r'^av-(step|app|fact|stat|shot|service)-\d+$')
def tag(els):
    for e in els:
        st = e.get('settings', {})
        if e['elType'] == 'container' and CARD.match(st.get('_element_id', '')):
            toks = (st.get('css_classes') or '').split()
            allt = toks + (st.get('_css_classes') or '').split()
            if 'av-reveal' not in allt and 'av-reveal-img' not in allt:
                st['css_classes'] = ' '.join(toks + ['av-reveal'])
        tag(e.get('elements', []))
tag(tree)
for sec in tree:
    sec['settings']['css_classes'] = ' '.join(((sec['settings'].get('css_classes') or '') + ' hn-anim').split())
print('entrance animations:', elementor_anim.convert({'elements': tree}))

# ---------------------------------------------------------------- report + write
cnt = {}
def count(els):
    for e in els:
        k = e.get('widgetType') or 'container'
        cnt[k] = cnt.get(k, 0) + 1
        count(e.get('elements', []))
count(tree)
left = []
def html_left(els):
    for e in els:
        if e.get('widgetType') == 'html': left.append(e['settings'].get('_title') or e['id'])
        html_left(e.get('elements', []))
html_left(tree)
print(cnt); print('html widgets left:', left)
json.dump(tree, open(os.path.join(HERE, 'data.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
