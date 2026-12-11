# Publications page rebuilt from native Elementor widgets (headings, text)
# inside flexbox containers, so every text and link is editable in the
# Elementor editor. Nothing stays in an HTML widget: the topic filter buttons
# are plain links (#topic-floor ...) and the rows carry pb-row--<topic>
# classes; ausvac-pages.js does the filtering. Layout and look come from
# publications-native.css (scoped to .av-native.av-page--publications).
# Animations: av-reveal markers become Elementor Entrance Animations
# (tools/elementor_anim.py); av-parallax stays in ausvac-pages.js.
import json, os, hashlib, sys
HERE = os.path.dirname(os.path.abspath(__file__))
UP = 'https://ausvac-mining.wsdfy.com/wp-content/uploads/'
_n = [0]
def uid(tag):
    _n[0] += 1
    return hashlib.md5(('pb-%s-%d' % (tag, _n[0])).encode()).hexdigest()[:7]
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
def img(url, alt, caption, cls):
    return {'id': uid('i'), 'elType': 'widget', 'widgetType': 'image',
            'settings': {'image': {'id': '', 'url': url, 'alt': alt}, 'image_size': 'full', 'align': 'left',
                         'caption_source': 'custom', 'caption': caption, '_css_classes': cls}, 'elements': []}
def btn(text, url, cls, ext=False):
    return {'id': uid('b'), 'elType': 'widget', 'widgetType': 'button',
            'settings': {'text': text, 'link': link(url, ext), '_css_classes': cls}, 'elements': []}
def eb(text, color): return h(text, 'pb-eb pb-eb--' + color)

# ---------------------------------------------------------------- 1 hero
def stat(v, l): return con('pb-stat', [h(v, 'pb-stat-v'), h(l, 'pb-stat-l')])
hero = con('pb-hero av-parallax', [
    con('pb-hero-in', [
        eb('PUBLICATIONS BY KRIS BIEGAJ', 'gold'),
        h('Publications by Kris Biegaj', 'pb-h1', 'h1'),
        txt('<p>Conference papers and presentations on mine floor material recovery, the Mobile Supersucker, mine access and mine safety – 1999 to 2022.</p>', 'pb-lead'),
        con('pb-stats', [stat('13', 'PAPERS'), stat('1999–2022', '23 YEARS'), stat('4', 'COUNTRIES')]),
        btn('KRIS BIEGAJ ON LINKEDIN', 'https://www.linkedin.com/in/krzysztof-kris-biegaj-45b96134?originalSubdomain=au', 'pb-btn pb-li', True),
    ]),
], tag='section', **bg(UP + '2026/10/ausvac-stock-32193624.jpeg'))

# ---------------------------------------------------------------- 2 latest papers
def fcard(mod, year, topic, title, conf, co=None):
    foot = [h(conf, 'pb-fc-conf')] + ([h(co, 'pb-fc-co')] if co else [])
    return con('pb-fcard pb-fcard--%s av-pb-x2 av-reveal' % mod, [
        h(year, 'pb-fc-big'),
        con('pb-fc-tags', [h(year, 'pb-tag pb-tag--gold'), h(topic, 'pb-tag pb-tag--glass')]),
        h(title, 'pb-fc-t'),
        con('pb-fc-foot', foot),
    ])
featured = con('pb-feat', [
    con('pb-wrap pb-feat-in', [
        con('pb-head', [con('pb-col', [eb('MOST RECENT', 'green'), h('Latest papers', 'pb-h2 av-reveal', 'h2')])]),
        con('pb-fcards', [
            fcard('green', '2022', 'MINE SAFETY', 'Safety at Home - This is where Mine Safety Starts',
                  'AusIMM MINESAFE INTERNATIONAL CONFERENCE PERTH AUSTRALIA AND ON-LINE 04 - 05 MAY 2022'),
            fcard('grey', '2021', 'MINE FLOOR RECOVERY', 'Mine Floor Material Recovery Must Become Part of Life of Mine Plan',
                  'AusIMM International Future Mining Conference, Perth Western Australia 06 - 09 December 2021',
                  'Co-author Dr. Simon C Dominy - Ex-Visiting Professor of WA School of Mines, Kalgoorlie - Curtin University'),
        ]),
    ]),
], tag='section')

# ---------------------------------------------------------------- 3 all publications
TOPICS = [('all', 'All', 13), ('floor', 'Mine floor recovery', 5), ('sucker', 'Mobile supersucker', 3),
          ('access', 'Mine access &amp; hoisting', 2), ('ops', 'Mine operations', 2), ('safety', 'Mine safety', 1)]
LABEL = {'floor': 'MINE FLOOR RECOVERY', 'sucker': 'MOBILE SUPERSUCKER', 'access': 'MINE ACCESS &amp; HOISTING',
         'ops': 'MINE OPERATIONS', 'safety': 'MINE SAFETY'}
PAPERS = [
    ('safety', '2022', 'PERTH · ONLINE', 'Safety at Home - This is where Mine Safety Starts',
     'AusIMM MINESAFE INTERNATIONAL CONFERENCE PERTH AUSTRALIA AND ON-LINE 04 - 05 MAY 2022', None),
    ('floor', '2021', 'PERTH', 'Mine Floor Material Recovery Must Become Part of Life of Mine Plan',
     'AusIMM International Future Mining Conference, Perth Western Australia 06 - 09 December 2021',
     'Co-author Dr. Simon C Dominy - Ex-Visiting Professor of WA School of Mines, Kalgoorlie - Curtin University'),
    ('floor', '2020', 'LONDON', 'Mine Floors Material Vacuuming not yet Part of Mining Cycle in Most Countries in the World and Governments, Mining Companies Executives and Shareholders Allow to Leave Behind Never to be Recovered Capitally Accessed and Broken High-Grade Ore Underground Worth Billions of Dollars',
     'MINEX Forum Europe 2020 - London July 2020', None),
    ('sucker', '2018', 'BRISBANE', 'Lowering Risk in Complex Mineralisation: Application of Mobile Supersucker Development',
     'Complex Orebodies 2018 AusImm Conference 19 – 21 November 2018 Brisbane', 'Co-author Dr. Simon C Dominy.'),
    ('floor', '2018', 'BRISBANE', 'Why do Governments Allow Mining Companies to Leave Behind Never to be Recovered High-grade Capitally Accessed Broken Ore Underground I.e. Wasting Billions of Dollars?',
     'Energy Mines and Money Australia Conference – Brisbane 20 – 21 June 2018.', None),
    ('floor', '2012', 'PERTH', 'Why Do Shareholders and Mining Executives Allow Mine Managers to Leave Behind High-Grade Broken Ore Underground?',
     'Proceedings of the AusIMM International Narrow Vein Mining Conference, Perth Western Australia, 26 - 27 March 2012.', None),
    ('floor', '2008', 'BALLARAT', 'Recovery of Broken Ore Stocks Left on the Mine Floor and Other Applications of Underground Mobile Supersucker',
     'Proceedings of the AusIMM Narrow Vein Mining Conference, Ballarat, Victoria, Australia, 14-15 October 2008.',
     '(Member of the Conference’s Organising Committee).'),
    ('sucker', '2003', 'BENDIGO', 'Lowering Orebody Risk in Complex Gold Veins – Application of Underground Mobile Supersucker Winzing',
     'Proceedings of the 5th International Mining Geology Conference, Bendigo, Australia, November 2003', 'Co-author Dr Simon C Dominy.'),
    ('ops', '2002', 'TOWNSVILLE', 'Attaining Proven Reserves Prior to Capital Commitment',
     'AusIMM Proceedings of the Underground Operators’ Conference, Townsville, Australia, July 2002.', None),
    ('ops', '1999', 'KALGOORLIE', 'One-pass Separation Blasting at CNGC Bullen Mine',
     'Western Mining Corporation Pty Ltd Mining Conference, 7-8 October 1999, Kalgoorlie, Western Australia.', None,
     (UP + 'ausvac-client/bullen-west-orebody-2001.jpg', 'Bullen West orebody variability, CNGC Norseman, 2001',
      'Bullen West orebody variability – CNGC, Norseman (2001). From Kris Biegaj’s presentation.')),
    ('access', '2000', 'ATHENS', 'Alternative Mine Access, Mining and Hoisting System for Underground Deposits',
     'Balkema, Proceedings of the 9th International Symposium on Mine Planning and Equipment Selection, Athens, Greece, November 2000.', None),
    ('access', '2000', 'BRISBANE', 'Alternative Mine Access and Hoisting System for Underground Deposits',
     'AusIMM Proceedings of the MassMin 2000 International Conference, Brisbane, Australia, November 2000.', None),
    ('sucker', '2000', 'LAS VEGAS', 'Underground Supersucker Winzing - Defining the Mining Environment',
     'Balkema, Mining in the New Millennium – Challenges and Opportunities, Proceedings of the American-Polish Mining Symposium, Las Vegas, Nevada, USA, October 2000.', None),
]
def chip(k, label, n):
    return con('pb-chip av-pb-x3' + (' is-on' if k == 'all' else ''), [h(label, 'pb-chip-l'), h(str(n), 'pb-chip-n')],
               tag='a', link=link('#topic-' + k))
def row(topic, year, place, title, conf, co, fig=None):
    body = [con('pb-row-tags', [h(LABEL[topic], 'pb-rtag pb-rtag--dark'), h(place, 'pb-rtag pb-rtag--line')]),
            h(title, 'pb-row-t'), h(conf, 'pb-row-conf')] + ([h(co, 'pb-row-co')] if co else []) + \
           ([img(fig[0], fig[1], fig[2], 'pb-row-fig')] if fig else [])
    return con('pb-row pb-row--%s av-pb-x4' % topic, [con('pb-row-y', [h(year, 'pb-row-year')]), con('pb-row-b', body)])
allpubs = con('pb-all', [
    con('pb-wrap pb-all-in', [
        con('pb-head pb-head--chips', [
            con('pb-col', [eb('ALL PUBLICATIONS', 'green'), h('Papers &amp; conference proceedings', 'pb-h2 av-reveal', 'h2')]),
            con('pb-chips', [chip(*t) for t in TOPICS]),
        ]),
        con('pb-list', [row(*p) for p in PAPERS]),
    ]),
], tag='section')

# ---------------------------------------------------------------- 4 contact
contact = con('pb-con', [
    con('pb-con-in', [
        btn('Request a copy of a paper or presentation', '/contact/', 'pb-btn pb-cta'),
    ]),
], tag='section')

root = {'id': uid('r'), 'elType': 'container', 'isInner': False,
        'settings': {'content_width': 'full', 'flex_direction': 'column', 'css_classes': 'av-page av-page--publications av-native',
                     'padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True},
                     'flex_gap': {'column': '0', 'row': '0', 'unit': 'px', 'isLinked': True}},
        'elements': [hero, featured, allpubs, contact]}
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import elementor_anim
print('entrance animations:', elementor_anim.convert({'elements': [root]}))
json.dump([root], open(os.path.join(HERE, 'data.json'), 'w', encoding='utf8'), ensure_ascii=False)
def count(e, c):
    if e['elType'] == 'widget': c[e['widgetType']] = c.get(e['widgetType'], 0) + 1
    for k in e.get('elements', []): count(k, c)
    return c
print(count(root, {}))
