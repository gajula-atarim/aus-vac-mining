# Services page rebuilt from native Elementor widgets (headings, text editor,
# buttons) inside flexbox containers, so every text, photo and link is
# editable in the Elementor editor. Two parts stay in HTML widgets because
# they are driven by code: the interactive projects explorer (map, project
# panel, timeline and card row – sv-explorer.html, unchanged) and the three
# document pop-up texts (sv-templates.html, unchanged). Layout and look come
# from services-native.css (scoped to .av-native.av-page--services).
# Animations: av-reveal / av-reveal-img markers become Elementor Entrance
# Animations (tools/elementor_anim.py); av-parallax stays in ausvac-pages.js. Writes data.json.
import json, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
UP = 'https://ausvac-mining.wsdfy.com/wp-content/uploads/'
CL = UP + 'ausvac-client/'
DOCS = UP + 'ausvac-docs/'
_n = [0]
def uid(tag):
    _n[0] += 1
    return hashlib.md5(('sv-%s-%d' % (tag, _n[0])).encode()).hexdigest()[:7]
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
def btn(text, url, cls):
    return {'id': uid('b'), 'elType': 'widget', 'widgetType': 'button',
            'settings': {'text': text, 'link': link(url), '_css_classes': cls}, 'elements': []}
def html(code, cls, title):
    return {'id': uid('x'), 'elType': 'widget', 'widgetType': 'html',
            'settings': {'html': code, '_css_classes': cls, '_title': title}, 'elements': []}
def src(name): return open(os.path.join(HERE, name), encoding='utf8').read()
def eb(text, color): return h(text, 'sv-eb sv-eb--' + color)
HL = '<span class="sv-hl">%s</span>'

# ---------------------------------------------------------------- 1 hero
def hlink(n, title, sub, url):
    return con('sv-hl-a av-sv-x1', [h(n, 'sv-hl-n'), con('sv-hl-t', [h(title, 'sv-hl-title'), h(sub, 'sv-hl-sub')]), h('↓', 'sv-hl-ar')],
               tag='a', link=link(url))
hero = con('sv-hero av-parallax', [
    con('sv-hero-in', [
        eb('SERVICES', 'gold'),
        h('Mine Floor Material Recovery &amp; Mining Consulting', 'sv-h1', 'h1'),
        txt('<p>The Mobile Supersucker recovers the broken ore that conventional LHD equipment and scrapers leave behind – backed by Business Improvement consulting on mines around the World.</p>', 'sv-lead'),
        con('sv-hero-links', [
            hlink('01', 'Mine Floor Material Recovery', 'Mobile Supersucker · 2003 – 2011', '#recovery'),
            hlink('02', 'Mining Consulting - Business Improvement', 'Australia · Russia · Ghana · Mongolia · Philippines', '#consulting'),
        ]),
    ]),
], tag='section', **bg(UP + '2026/10/ausvac-stock-10016029.jpeg'))

# ---------------------------------------------------------------- 2 why it matters
def step(n, mod, label, title, body):
    return con('sv-step av-reveal', [
        con('sv-step-top', [h(n, 'sv-step-n sv-step-n--' + mod), h(label, 'sv-step-l')]),
        h(title, 'sv-step-t'), h(body, 'sv-step-b'),
    ])
why = con('sv-why', [
    con('sv-wrap sv-why-in', [
        con('sv-why-top', [
            con('sv-col sv-col--24', [
                eb('WHY IT MATTERS', 'green'),
                txt('<p>' + HL % 'Billions of Dollars' + ' have been, and continue to be wasted by Companies and Governments Globally due to the lack of legislation for the recovery of already broken ore left behind/wasted on mine floors – never to be recovered.</p>', 'sv-why-lead av-reveal'),
            ]),
            con('sv-why-photo av-reveal', [
                con('sv-why-badge', [h('~0.5 m+', 'sv-why-badge-v'), h('HIGH-GRADE ORE<br>LEFT ON THE FLOOR', 'sv-why-badge-l')]),
            ], **bg(UP + '2026/10/ausvac-stock-38011586.jpeg')),
        ]),
        con('sv-steps', [
            step('01', 'ink', 'THE PROBLEM', 'Ore left behind', 'Conventional loaders and scrapers on an uneven mine floor leave broken ore behind.'),
            step('02', 'green', 'THE CAUSE', 'Grade enhancement', 'The “milling effect”, presence of water and gravity force concentrate grade in the floor material.'),
            step('03', 'gold', 'THE COST', 'Never recovered', 'Without legislation, recovery is not part of the normal mining cycle – revenue and royalties are lost.'),
        ]),
    ]),
], tag='section')

# ---------------------------------------------------------------- 3 mine floor recovery
def rstat(v, l): return con('sv-rstat av-reveal', [h(v, 'sv-rstat-v'), h(l, 'sv-rstat-l')])
recovery = con('sv-rec', [
    h('01', 'sv-bignum sv-bignum--l'),
    con('sv-wrap sv-split', [
        con('sv-rec-photos', [
            con('sv-rec-a av-reveal', [], **bg(CL + 'mine-floor-vacuuming-kambalda-2007.jpg')),
            con('sv-rec-b av-reveal', [], **bg(UP + '2026/10/ausvac-stock-29351659.jpeg')),
            con('sv-rec-b1', [h('40.02 <span>g/t Au</span>', 'sv-rec-b1-v'), h('HARLEQUIN FLOOR SAMPLE · 131.9 KG', 'sv-rec-b1-l')]),
            con('sv-rec-b2', [h('Ø 200MM / 8 INCH', 'sv-rec-b2-v'), h('SUCTION HOSE · KAMBALDA 2007', 'sv-rec-b2-l')]),
        ]),
        con('sv-col sv-col--22', [
            eb('01 · MOBILE SUPERSUCKER', 'green'),
            h('Mine Floor Material Recovery Should Become Part of Life of Mine Plan', 'sv-h2 av-reveal', 'h2'),
            txt('<p>~0.5 m+ thick high-grade ore left behind on mine floors had been vacuumed on gold and nickel mines in Australia by Ausvac Mining PL in 2003–2011.</p>', 'sv-rec-lead av-reveal'),
            txt('<p>When using conventional loaders/scrapers due to the “milling effect”, presence of water and gravity force – ' + HL % 'significant grade enhancement occurs in the ore left behind on mine floors.' + '</p>', 'sv-rec-p av-reveal'),
            con('sv-rstats', [rstat('40 t', 'per shift with two (2) operators'), rstat('1–2 oz', 'gold grades vacuumed +++'), rstat('8%', 'nickel grades, average +')]),
            con('sv-rec-list av-reveal', [
                h('WHERE FLOOR MATERIAL IS LEFT BEHIND', 'sv-lbl'),
                txt('<ul><li>Ore drives</li><li>Open stopes (remote-controlled vacuuming)</li><li>Footwalls of low-angle dipping stopes</li><li>Top of the last lift in cut &amp; fill / under-hand cut &amp; fill</li><li>Tops of pillars left behind for geotechnical reasons</li><li>Underground sumps</li><li>Mills, sumps and machine-cleaning bays on surface</li><li>Selective mining of high-grade ore in open pits</li></ul>', 'sv-rec-ul'),
            ]),
        ]),
    ]),
], tag='section', _element_id='recovery')

# ---------------------------------------------------------------- 4 projects
def pstat(v, u, body): return con('sv-pstat av-reveal', [con('sv-pstat-top', [h(v, 'sv-pstat-v'), h(u, 'sv-pstat-u')]), h(body, 'sv-pstat-b')])
projects = con('sv-proj', [
    con('sv-wrap sv-proj-in', [
        con('sv-head2', [
            con('sv-col sv-col--12', [eb('EIGHT HANDS-ON PROJECTS · 2003 – 2011', 'gold'), h('Gold &amp; nickel mine floor vacuuming in Australia', 'sv-h2 sv-h2--light av-reveal', 'h2')]),
            txt('<p>Four gold and four nickel projects across Western Australia and Victoria. Click a site on the map, or a card below, to see each project.</p>', 'sv-proj-intro'),
        ]),
        html(src('sv-explorer.html'), 'sv-explorer', 'Projects explorer (map, project panel, timeline, card row)'),
        con('sv-pstats', [
            pstat('5 → 40', 't / shift', 'No more than five (5) tonnes/shift in 2003; now 40 t/shift easily achievable with two (2) operators – continuous roster on one or two shifts per day, with additional vacuuming capacity available.'),
            pstat('4', 'gold projects', '1–2 oz +++ grades vacuumed.'),
            pstat('4', 'nickel projects', 'Average 8% + grades vacuumed.'),
            pstat('40.02', 'g/t Au', '131.9 kg in-stope decline floor sample, CNGC Harlequin, Norseman WA – last five (5) bottom layers taken with a small vacuum cleaner to the solid floor by Kris Biegaj (then Mining Manager), 2001.'),
        ]),
    ]),
], tag='section', _element_id='projects', **bg(UP + '2026/10/ausvac-stock-31543700-scaled.jpeg'))

# ---------------------------------------------------------------- 5 benefits
def bcard(n, label, title, img, mod):
    return con('sv-bcard sv-bcard--%s av-sv-x5 av-reveal' % mod, [
        con('sv-bcard-in', [h(n, 'sv-bcard-n'), h(label, 'sv-bcard-l'), h(title, 'sv-bcard-t')]),
    ], **bg(img))
def rtile(label, value, sub, grey=False):
    return con('sv-rtile av-reveal' + (' sv-rtile--grey' if grey else ''), [h(label, 'sv-rtile-l'), h(value, 'sv-rtile-v'), txt('<p>' + sub + '</p>', 'sv-rtile-s')])
def stage(n, title, body=None):
    kids = [h(n, 'sv-stage-n'), h(title, 'sv-stage-t')]
    if body: kids.append(h(body, 'sv-stage-b'))
    return con('sv-stage', kids)
PY = '<strong>per year</strong>'
benefits = con('sv-ben', [
    con('sv-wrap sv-ben-in', [
        con('sv-head2 sv-head2--380', [
            con('sv-col sv-col--12', [eb('RECOVERY WILL PROVIDE', 'green'), h('Value for companies, governments &amp; the land', 'sv-h2 av-reveal', 'h2')]),
            txt('<p>Billions of Dollars have been, and continue to be wasted by Companies and Governments Globally due to the lack of legislation for the recovery of already broken ore left behind/wasted on mine floors – never to be recovered.</p>', 'sv-body'),
        ]),
        con('sv-bcards', [
            bcard('01', 'MINING COMPANIES', 'Significant additional revenue for mining companies.', CL + 'surface-sump-after-cleanup-2003.jpg', 'green'),
            bcard('02', 'GOVERNMENTS', 'Additional royalties for Governments – including compensation funds for Indigenous Australians.', UP + '2026/10/ausvac-broken-ore-recovery.jpg', 'brown'),
            bcard('03', 'REHABILITATION', 'Additional funds for rehabilitation of mined waste disposed of on surface.', UP + '2026/10/ausvac-stock-13224687.jpeg', 'ink'),
        ]),
        con('sv-rev av-reveal', [
            con('sv-head2 sv-head2--340', [
                con('sv-col sv-col--10', [eb('EXTRA REVENUE FROM MINE FLOORS', 'green'), h('What the floor material is worth', 'sv-h3', 'h3')]),
                txt('<p>Extra revenue on typical smaller/medium-size Australian gold and nickel mines with the Ausvac Mining PL vacuuming technology – <strong>after all costs are deducted</strong>: mine floor vacuuming, ore transportation, milling and roasting where applicable. Calculated from the typical length and width of excavations in the eight (8) projects, 2003 – 2011.</p>', 'sv-body'),
            ]),
            con('sv-rtiles', [
                rtile('GOLD · 5 g/t', 'A$13.6M', PY + ' (A$13,631,005) · A$1,135,917 per month'),
                rtile('GOLD · 62.2 g/t', 'A$190.2M', PY + ' (A$190,151,436) · A$15,845,953 per month'),
                rtile('NICKEL · 2.0%', 'A$126.5K', PY + ' (A$126,499) · A$10,542 per month', True),
                rtile('NICKEL · 8.6%', 'A$20.2M', PY + ' (A$20,196,630) · A$1,683,052 per month', True),
            ]),
            con('sv-rev-foot', [
                txt('<p><strong>Prices on 13 08 2026:</strong> gold US$4,387.50/oz · nickel US$16,849.60/t · AUD/USD 0.705</p><p>Extra revenue from other metals (copper +++) recovered by vacuuming is not included.</p>', 'sv-rev-note'),
                con('sv-rev-btns', [
                    btn('CALCULATIONS (XLS) ↓', DOCS + 'ausvac-gold-nickel-prices-13-08-2026.xlsx', 'sv-dl sv-dl--line'),
                    btn('PRESENTATION (PPTX) ↓', DOCS + 'ausvac-mine-floor-material-recovery-presentation.pptx', 'sv-dl sv-dl--gold'),
                ]),
            ]),
        ]),
        con('sv-stages-box av-reveal', [
            con('sv-stages-head', [h('MINING PROJECT STAGES', 'sv-eb sv-eb--green sv-eb--plain'), h('Mine floor cleaning/vacuuming is globally not yet part of the mining cycle – it should be planned into the project from the studies onwards.', 'sv-stages-note')]),
            con('sv-stages', [
                stage('01', 'Studies', 'Exploration, Pre-feasibility study, Feasibility study, Mineral Resources/Ore Reserves/Life of Mine Plans'),
                stage('02', 'Approvals', 'Approvals and finance secured/obtained'),
                stage('03', 'Development', 'Development in waste to access ore and disposal of mined waste, including diamond drill/sludge ore definition drilling cuddies'),
                stage('04', 'Mining'),
                stage('05', 'Closure', 'Rehabilitation of mined waste disposed of on surface and mine closure'),
            ]),
        ]),
    ]),
], tag='section')

# ---------------------------------------------------------------- 6 machine
def feat(n, t): return con('sv-feat av-sv-x6 av-reveal', [h(n, 'sv-feat-n'), h(t, 'sv-feat-t')])
machine = con('sv-mach', [
    con('sv-wrap sv-mach-in', [
        con('sv-col sv-col--22', [
            eb('THE MACHINE TODAY', 'gold'),
            h('Truly mobile. Ready for the next mine.', 'sv-h2 sv-h2--light av-reveal', 'h2'),
            txt('<p>Sampling and testwork should be undertaken in support of mine designs, Feasibility studies and LOM plans – metals/precious stones loss to mine floors should be modelled and included in project studies. The JORC Code (2012) must be applied in the context of Sections 37–41 and Table 1, and <span class="sv-gold">modifications to the JORC Code are needed</span> to address the challenge of potential revenue loss. Mine floor material recovery should be included in Pre-feasibility/Feasibility Studies, Ore Reserves estimation and Life of Mine Plans – and carried out while ventilation, compressed air, dewatering and all infrastructure are fully operational, not after the mine is flooded or put on care and maintenance. Where appropriate, vacuuming must be introduced to new and operating mines.</p>', 'sv-mach-p'),
            h('Krzysztof (Kris) Biegaj FAusIMM, Ausvac Mining Pty Ltd · Co-author Prof. Dr Simon C Dominy FAusIMM (CP), Camborne School of Mines, University of Exeter · Member of PERC (Pan-European Reserves and Resources Reporting Committee)', 'sv-mach-credit'),
        ]),
        con('sv-feats', [
            feat('01', 'Truly mobile – track-mounted, 8.3 t, 2.2 m W × 2.95 m H × 5.3 m L'),
            feat('02', 'Remote-control ready for open stopes'),
            feat('03', 'Diesel, easy to convert to electric; dust control &amp; ROPS/FOPS'),
            feat('04', 'Suited to high-altitude mines, incl. South America'),
        ]),
    ]),
], tag='section', **bg(CL + 'kris-biegaj-kalgoorlie-expo-2003-large.jpg', 'center bottom'))

# ---------------------------------------------------------------- 7 consulting
def crow(n, t): return con('sv-crow av-sv-x7 av-reveal', [h(n, 'sv-crow-n'), h(t, 'sv-crow-t')])
DOT = '<span class="sv-dot">·</span>'
consulting = con('sv-con', [
    h('02', 'sv-bignum sv-bignum--r'),
    con('sv-wrap sv-split', [
        con('sv-col sv-col--22', [
            eb('02 · CONSULTING', 'green'),
            h('Mining Consulting - Business Improvement', 'sv-h2 av-reveal', 'h2'),
            txt('<p>Major work in various parts of the World aimed at the improvement of mine safety, productivity, efficiencies and significant reduction of ore dilution and pollution to environment; Reduction of costs in a safe manner (details are in Kris Biegaj\'s CV in Company Section).</p>', 'sv-con-p av-reveal'),
            con('sv-crows', [crow('01', 'Mine safety'), crow('02', 'Productivity &amp; efficiencies'), crow('03', 'Reduction of ore dilution'),
                             crow('04', 'Reduction of pollution to environment'), crow('05', 'Reduction of costs in a safe manner')]),
            btn("VIEW KRIS BIEGAJ'S CV", '/company/', 'sv-cv-btn'),
        ]),
        con('sv-con-vis', [
            con('sv-con-photo av-reveal', [], **bg(UP + '2026/10/ausvac-stock-33074372.jpeg')),
            con('sv-con-badge', [
                h('WORKED IN', 'sv-con-badge-l'),
                txt('<p>Australia' + DOT + 'Russia' + DOT + 'Kazakhstan' + DOT + 'Ghana' + DOT + 'Mongolia' + DOT + 'Philippines</p>', 'sv-con-places'),
            ]),
        ]),
    ]),
], tag='section', _element_id='consulting')

# ---------------------------------------------------------------- 8 documents
def drow(code, mod, label, title, arrow, url, ext=False):
    return con('sv-drow av-sv-xa', [
        h(code, 'sv-drow-ic sv-drow-ic--' + mod),
        con('sv-drow-t', [h(label, 'sv-drow-l'), h(title, 'sv-drow-title')]),
        h(arrow, 'sv-drow-ar'),
    ], tag='a', link=link(url, ext))
documents = con('sv-docs', [
    con('sv-wrap sv-docs-in', [
        con('sv-head2 sv-head2--380', [
            con('sv-col sv-col--14', [eb('PRESENTATIONS · PRICES · PRESS', 'gold'), h('Documents &amp; downloads', 'sv-h2 sv-h2--light av-reveal', 'h2')]),
            h('Gold and Nickel prices updated on 13 08 2026', 'sv-docs-badge'),
        ]),
        con('sv-docs-grid', [
            con('sv-feat-doc av-sv-x9', [
                con('sv-feat-doc-in', [
                    h('FEATURED · POWERPOINT PRESENTATION', 'sv-tag'),
                    h('Mine Floor Material Recovery Should Become Part of Life of Mine Plan', 'sv-feat-doc-t'),
                    h('Presentation by Kris Biegaj FAusIMM &amp; Prof. Simon C Dominy · Au &amp; Ni prices 13 08 2026', 'sv-feat-doc-s'),
                    h('PowerPoint (.pptx) · 9.9 MB · includes the Excel calculations', 'sv-feat-doc-m'),
                    h('DOWNLOAD POWERPOINT', 'sv-feat-doc-btn'),
                ]),
            ], tag='a', link=link(DOCS + 'ausvac-mine-floor-material-recovery-presentation.pptx'), **bg(UP + '2026/10/ausvac-stock-40005425.jpeg')),
            con('sv-drows', [
                drow('XLS', 'gold', 'SPREADSHEET', 'Gold and Nickel prices updated on 13 08 2026', '↓', DOCS + 'ausvac-gold-nickel-prices-13-08-2026.xlsx'),
                drow('ASX', 'grey', 'PRESS', 'ASX Appointments MUB 03 05 2013 – Page 13 &amp; 14', '↗', '#asx'),
                drow('Q&amp;A', 'grey', 'PRESS', 'Ken Brinsden Q&amp;A Top of Second Column (17/03/2012)', '↗', '#qa'),
                drow('“ ”', 'gold', 'REFERENCES', 'Testimonials', '→', '#testimonials'),
                drow('PDF', 'grey', 'REFERENCE', 'JORC Code Review Update – JORC, 28 June 2021', '↗', DOCS + 'ausvac-jorc-code-review-update-2021.pdf', True),
            ]),
        ]),
        con('sv-cta av-sv-xb', [
            h('Discuss mine floor recovery or a Business Improvement review', 'sv-cta-t'),
            con('sv-cta-go', [h('CONTACT US', 'sv-cta-l'), h('→', 'sv-cta-ar')]),
        ], tag='a', link=link('/contact/')),
        html(src('sv-templates.html'), 'sv-docs-tpl', 'Document pop-up texts (ASX, Q&A, Testimonials)'),
    ]),
], tag='section')

root = {'id': uid('r'), 'elType': 'container', 'isInner': False,
        'settings': {'content_width': 'full', 'flex_direction': 'column', 'css_classes': 'av-page av-page--services av-native',
                     'padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True},
                     'flex_gap': {'column': '0', 'row': '0', 'unit': 'px', 'isLinked': True}},
        'elements': [hero, why, recovery, projects, benefits, machine, consulting, documents]}
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import elementor_anim
print('entrance animations:', elementor_anim.convert({'elements': [root]}))
json.dump([root], open(os.path.join(HERE, 'data.json'), 'w', encoding='utf8'), ensure_ascii=False)
def count(e, c):
    if e['elType'] == 'widget': c[e['widgetType']] = c.get(e['widgetType'], 0) + 1
    for k in e.get('elements', []): count(k, c)
    return c
print(count(root, {}))
