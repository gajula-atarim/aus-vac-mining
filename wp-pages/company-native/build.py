# Company page rebuilt from native Elementor widgets (headings, text editor,
# image, HTML only for the two CV pop-up texts) inside flexbox containers, so
# every text, photo and link is editable in the Elementor editor. Layout and
# look come from company-native.css (scoped to .av-native.av-page--company).
# Writes data.json.
import json, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
UP = 'https://ausvac-mining.wsdfy.com/wp-content/uploads/'
_n = [0]
def uid(tag):
    _n[0] += 1
    return hashlib.md5(('co-%s-%d' % (tag, _n[0])).encode()).hexdigest()[:7]
def con(cls, kids, tag='div', **extra):
    s = {'content_width': 'full', 'css_classes': cls, 'html_tag': tag,
         'padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True},
         'flex_gap': {'column': '0', 'row': '0', 'unit': 'px', 'isLinked': True}}
    s.update(extra)
    return {'id': uid('c'), 'elType': 'container', 'isInner': True, 'settings': s, 'elements': kids}
def bg(url, pos='center center'):
    return {'background_background': 'classic', 'background_image': {'id': '', 'url': url},
            'background_position': pos, 'background_size': 'cover', 'background_repeat': 'no-repeat'}
def link(url, ext=False): return {'url': url, 'is_external': 'on' if ext else '', 'nofollow': ''}
def h(title, cls, tag='div'):
    return {'id': uid('h'), 'elType': 'widget', 'widgetType': 'heading',
            'settings': {'title': title, 'header_size': tag, '_css_classes': cls}, 'elements': []}
def txt(html, cls):
    return {'id': uid('t'), 'elType': 'widget', 'widgetType': 'text-editor',
            'settings': {'editor': html, '_css_classes': cls}, 'elements': []}
def img(url, alt, cls):
    return {'id': uid('i'), 'elType': 'widget', 'widgetType': 'image',
            'settings': {'image': {'id': '', 'url': url, 'alt': alt}, 'image_size': 'full', '_css_classes': cls}, 'elements': []}
def html(code, cls, title):
    return {'id': uid('x'), 'elType': 'widget', 'widgetType': 'html',
            'settings': {'html': code, '_css_classes': cls, '_title': title}, 'elements': []}

# ---------------------------------------------------------------- 1 hero
hero = con('co-hero av-parallax', [
    con('co-hero-in', [
        h('COMPANY · CURRICULUM VITAE', 'co-eb co-eb--gold'),
        h('Biography of Krzysztof (Kris) Biegaj', 'co-h1', 'h1'),
        txt('<p>Director/Owner of Ausvac Mining P/L</p>', 'co-lead'),
    ]),
], tag='section', **bg(UP + '2026/10/ausvac-stock-18928150.jpeg'))

# ---------------------------------------------------------------- 2 profile
def qual(n, title, sub):
    return con('co-qual av-co-x1 av-reveal', [h(n, 'co-qual-n'), h(title, 'co-qual-t'), h(sub, 'co-qual-s')])

profile = con('co-prof', [
    con('co-prof-top', [
        con('co-photo av-reveal', [
            img(UP + '2026/10/kris-biegaj-supersucker.jpg', 'Kris Biegaj with the Ausvac Mobile Supersucker', 'co-photo-img av-reveal-img'),
            con('co-photo-cap', [h('Krzysztof (Kris) Biegaj', 'co-cap-n'), h('DIRECTOR / OWNER', 'co-cap-r')]),
        ]),
        con('co-prof-txt', [
            h('CO-FOUNDER &amp; DIRECTOR', 'co-eb co-eb--green'),
            h('Mining Engineer with 40 years+ experience', 'co-h2 av-reveal', 'h2'),
            txt('<p>Krzysztof (Kris) Biegaj, the co-founder and Director/Owner of the Ausvac Mining Pty Ltd is a qualified Mining Engineer (Bachelor Degree with Honours from Wroclaw Technical University, Poland) with 40 years+ experience in: KGHM – Biggest in the World U/G Copper/Silver Mining Corporation (practices when studying at Wroclaw University), Walbrzych Underground Coal Mine in Poland (with &gt;6,000 People U/G - practical training, U/G Shift Boss, A/g Section Superintendent and Mines Rescue Superintendent in Walbrzych Regional Mines Rescue Station with &gt;25,000 People working U/G in the 500 year old coal mining region).</p>', 'co-body av-reveal'),
        ]),
    ]),
    con('co-quals-wrap', [
        con('co-quals', [
            qual('01', 'Mining Engineer', 'Bachelor Degree with Honours, Wroclaw Technical University, Poland'),
            qual('02', 'WA 1-st Class Mine Manager', 'Certificates of Competency – Metalliferous and Coal'),
            qual('03', 'AusIMM Fellow', 'Australasian Institute of Mining and Metallurgy – Member since 1992, Fellow since 2026'),
            qual('04', '40 years+ Experience', 'Underground &amp; open pit – Poland, Australia, Russia, Kazakhstan, Ghana, Mongolia, Philippines'),
        ]),
    ]),
], tag='section')

# ---------------------------------------------------------------- 3 career
def step(year, place, title, body):
    return con('co-tl-row av-reveal', [
        con('co-tl-year', [h(year, 'co-tl-y'), h(place, 'co-tl-p')]),
        con('co-tl-card', [h(title, 'co-tl-t'), txt('<p>' + body + '</p>', 'co-tl-b')]),
    ])

career = con('co-career', [
    con('co-career-in', [
        con('co-head', [h('CAREER', 'co-eb co-eb--gold'), h('From Poland to Kalgoorlie and beyond', 'co-h2 co-h2--big av-reveal', 'h2')]),
        con('co-tl', [
            step('Poland', 'KGHM · WALBRZYCH', 'Mining Engineer, Shift Boss &amp; Mines Rescue Superintendent',
                 'KGHM – Biggest in the World U/G Copper/Silver Mining Corporation (practices when studying at Wroclaw University), Walbrzych Underground Coal Mine in Poland (with &gt;6,000 People U/G - practical training, U/G Shift Boss, A/g Section Superintendent and Mines Rescue Superintendent in Walbrzych Regional Mines Rescue Station with &gt;25,000 People working U/G in the 500 year old coal mining region).'),
            step('1986 – 2002', 'MELBOURNE · KARRATHA · KALGOORLIE · NORSEMAN', 'Engineering, WA Department of Mines &amp; mine management',
                 'Since March 1986 living and working in Australia, Melbourne (Mechanical/Design Engineer in Forklift Engineering PL). From February 1987 onwards working in Mining Industry: Western Australian Department of Mines (2 years as Senior Ventilation Officer in Karratha and 2.5 years as District Inspector of Mines in Kalgoorlie/Deputy Regional Mining Engineer), April 1992 to 2002 - management of underground nickel and gold mines with WMC Resources Limited/CNGC (&gt;10 years including open pit gold operations at CNGC in Norseman). As Mining Manager at CNGC in Norseman for five years (then part of WMC Resources), Kris ran one of the world’s first-quartile, lowest-cost gold producers – when the gold price was about twenty times lower than today.'),
            step('2000', 'KALGOORLIE, WA', 'Ausvac Mining Pty Ltd established',
                 'The Ausvac Mining Pty Ltd was established in 2000 in Kalgoorlie in Western Australia (together with Paul Maher - then the Business Partner), where the first in Australia (possibly in the World) truly mobile underground supersucker/giant highly efficient mobile vacuum cleaner was designed and constructed, initially to carry out underground winzing. Due to the lack of interest from the Australian mining industry to carry out winzing, the machine was modified to carry out vacuuming/recovery of high-grade ore left behind on mine floors and to carry out underground/surface sumps and mills clean-downs.'),
            step('2002 – Today', 'INTERNATIONAL', 'Mine Management &amp; Mining Consultant – Business Improvement',
                 'From mid - 2002 to date (in-between the eight hands-on Supersucker mine floor material recovery projects in 2003-2011 in Australia), Kris Biegaj has been performing various Mine Management/Mining Consultant – Business Improvement roles on gold and metalliferous mines (both underground and open pit – iron ore included) in Far-East Siberia in Russia, Kazakhstan, Kamchatka in Russia, Australia and Ghana. Most recently, Kris Biegaj has been working as Mine Manager/Project Manager/Mining Manager/Relieve General Manager/Registered Manager, Executive Manager – Mining, Mining Consultant – Business Improvement in Australia, Russia, Ghana, Mongolia and Philippines.'),
        ]),
    ]),
], tag='section')

# ---------------------------------------------------------------- 4 worldwide
def ctry(n, name, sub, region, gold=False):
    return con('co-ctry av-co-x2 av-reveal', [
        h(n, 'co-ctry-n'),
        con('co-ctry-t', [h(name, 'co-ctry-name'), h(sub, 'co-ctry-sub')]),
        h(region, 'co-ctry-tag' + (' co-ctry-tag--gold' if gold else '')),
    ])

HL = '<span class="co-hl">%s</span>'
world = con('co-world', [
    con('co-world-in', [
        con('co-world-top', [
            con('co-seven av-reveal', [
                h('WORLDWIDE', 'co-eb co-eb--gold co-eb--plain'),
                con('co-seven-n', [h('7', 'co-seven-big'), h('COUNTRIES<br>4 CONTINENTS', 'co-seven-l')]),
                h('Underground &amp; open pit operations on four continents', 'co-seven-h', 'h2'),
            ], **bg(UP + '2026/10/ausvac-stock-32594486.jpeg')),
            con('co-ctries', [
                ctry('01', 'Poland', 'KGHM · Walbrzych coal mining region', 'EUROPE'),
                ctry('02', 'Australia', 'Western Australia · Victoria', 'OCEANIA', True),
                ctry('03', 'Russia', 'Far-East Siberia · Kamchatka', 'ASIA'),
                ctry('04', 'Kazakhstan', 'Gold &amp; metalliferous mines', 'ASIA'),
                ctry('05', 'Mongolia', 'Mine management', 'ASIA'),
                ctry('06', 'Philippines', 'Mine management', 'ASIA'),
                ctry('07', 'Ghana', 'Gold &amp; metalliferous mines', 'AFRICA'),
            ]),
        ]),
        con('co-cert av-reveal', [
            con('co-cert-txt', [
                con('co-cert-head', [
                    h('CERTIFICATION &amp; MEMBERSHIP', 'co-eb co-eb--green co-eb--plain'),
                    con('co-chips', [h('METALLIFEROUS', 'co-chip'), h('COAL', 'co-chip'), h('AUSIMM 1992 · FELLOW 2026', 'co-chip co-chip--dark')]),
                ]),
                txt('<p>Kris Biegaj holds ' + HL % 'WA 1-st Class Mine Manager’s Certificates of Competency' +
                    ' - both Metalliferous and Coal and has been a Member of the ' + HL % 'Australasian Institute of Mining and Metallurgy (AusIMM)' +
                    ' since 1992, and a ' + HL % 'Fellow since 2026' + '.</p>', 'co-cert-p'),
            ]),
            con('co-cert-img', [], **bg(UP + '2026/10/ausvac-stock-10051384.jpeg')),
        ]),
    ]),
], tag='section')

# ---------------------------------------------------------------- 5 CV
def cvcard(big, tag, title, sub, url):
    return con('co-cvc av-co-x3 av-reveal', [
        h(big, 'co-cvc-big'),
        h(tag, 'co-cvc-tag'),
        con('co-cvc-foot', [
            con('co-cvc-t', [h(title, 'co-cvc-title'), h(sub, 'co-cvc-sub')]),
            h('↓', 'co-cvc-ico'),
        ]),
    ], tag='a', link=link(url))

def tpl_html():
    # the two CV pop-up texts, copied unchanged from the old CV section
    old = json.load(open(os.path.join(HERE, 'old-cv.json'), encoding='utf8'))['html']
    i = old.index('<template data-av-doc="cv-ru">')
    j = old.rindex('</template>') + len('</template>')
    return old[i:j]

cv = con('co-cv', [
    con('co-cv-in', [
        con('co-cv-head', [
            con('co-head', [h('CURRICULUM VITAE', 'co-eb co-eb--gold'), h('Ausvac Mining pty ltd', 'co-h2 co-h2--big av-reveal', 'h2')]),
            txt('<p>Krzysztof (Kris) Biegaj · Director/Owner of Ausvac Mining P/L</p>', 'co-cv-sub'),
        ]),
        con('co-cv-cards', [
            cvcard('DOC', 'ENGLISH', 'CV English - Word', 'Microsoft Word document', UP + 'ausvac-docs/kris-biegaj-cv-english.docx'),
            cvcard('RU', 'РУССКИЙ', 'CV Russian', 'Russian language version', '#cv-ru'),
            cvcard('PDF', 'ENGLISH', 'CV English - PDF', 'Print-ready PDF', '#cv-pdf'),
        ]),
        html(tpl_html(), 'co-cv-docs', 'CV pop-up texts (Russian CV, PDF CV)'),
    ]),
], tag='section', **bg(UP + '2026/10/ausvac-stock-10016029.jpeg'))

root = {'id': uid('r'), 'elType': 'container', 'isInner': False,
        'settings': {'content_width': 'full', 'flex_direction': 'column', 'css_classes': 'av-page av-page--company av-native',
                     'padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True},
                     'flex_gap': {'column': '0', 'row': '0', 'unit': 'px', 'isLinked': True}},
        'elements': [hero, profile, career, world, cv]}
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import elementor_anim
print('entrance animations:', elementor_anim.convert({'elements': [root]}))
json.dump([root], open(os.path.join(HERE, 'data.json'), 'w', encoding='utf8'), ensure_ascii=False)
def count(e, c):
    if e['elType'] == 'widget': c[e['widgetType']] = c.get(e['widgetType'], 0) + 1
    for k in e.get('elements', []): count(k, c)
    return c
print(count(root, {}))
