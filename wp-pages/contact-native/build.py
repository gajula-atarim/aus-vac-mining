# Contact page rebuilt from native Elementor widgets (headings, text, buttons,
# icons, Google Maps, shortcode) inside flexbox containers, so every text, link,
# photo and contact detail is editable in the Elementor editor. Layout and look
# come from contact-native.css (scoped to .av-page--contact). Writes data.json.
import json, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
UP = 'https://ausvac-mining.wsdfy.com/wp-content/uploads/'
_n = [0]
def uid(tag):
    _n[0] += 1
    return hashlib.md5(('ct-%s-%d' % (tag, _n[0])).encode()).hexdigest()[:7]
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
def txt(html, cls): return {'id': uid('t'), 'elType': 'widget', 'widgetType': 'text-editor', 'settings': {'editor': html, '_css_classes': cls}, 'elements': []}
def icon(value, lib, cls): return {'id': uid('i'), 'elType': 'widget', 'widgetType': 'icon', 'settings': {'selected_icon': {'value': value, 'library': lib}, '_css_classes': cls}, 'elements': []}
def btn(text, url, cls, ico=None, ext=False):
    s = {'text': text, 'link': link(url, ext), '_css_classes': cls}
    if ico: s.update({'selected_icon': {'value': ico[0], 'library': ico[1]}, 'icon_align': 'left'})
    return {'id': uid('b'), 'elType': 'widget', 'widgetType': 'button', 'settings': s, 'elements': []}

hero = con('ct-hero', [
    con('ct-hero-in', [
        h('CONTACT US', 'ct-eb ct-eb--gold'),
        h('Let’s recover what’s left on your mine floor', 'ct-h1', 'h1'),
        txt('<p>18A Cambey Way, Brentwood, Western Australia 6153, Perth</p>', 'ct-lead'),
        con('ct-hero-btns', [
            btn('+61 (0) 409 883 020', 'tel:+61409883020', 'ct-btn-call', ('fas fa-phone-alt', 'fa-solid')),
            btn('SEND A MESSAGE ↓', '#form', 'ct-btn-ghost'),
        ]),
    ]),
], tag='section', background_background='classic',
   background_image={'id': '', 'url': UP + '2026/10/ausvac-stock-29351659.jpeg'},
   background_position='center center', background_size='cover', background_repeat='no-repeat')

def card(kind, label, ico, value, sub, url, ext=False):
    return con('ct-card ct-card--' + kind, [
        con('ct-card-top', [h(label, 'ct-card-l'), icon(ico[0], ico[1], 'ct-card-i')]),
        h(value, 'ct-card-v'),
        h(sub, 'ct-card-s'),
    ], tag='a', link=link(url, ext))

def row(ico, label, value, url, ext=False):
    return con('ct-li', [
        icon(ico[0], ico[1], 'ct-li-i'),
        con('ct-li-t', [h(label, 'ct-li-l'), h(value, 'ct-li-v')]),
        h('→', 'ct-li-a'),
    ], tag='a', link=link(url, ext))

main = con('ct-main', [
    con('ct-wrap', [
        con('ct-head', [h('AUSVAC MINING PTY LTD', 'ct-eb ct-eb--green'), h('Get in touch', 'ct-h2', 'h2')]),
        con('ct-cards', [
            card('call', 'CALL', ('fas fa-phone-alt', 'fa-solid'), '+61 (0) 409 883 020', 'Mobile (Pref.)', 'tel:+61409883020'),
            card('mail', 'E-MAIL', ('fas fa-at', 'fa-solid'), 'ausvacmining@iinet.net.au', 'ausvacmining52@gmail.com', 'mailto:ausvacmining@iinet.net.au'),
            card('visit', 'VISIT', ('fas fa-map-marker-alt', 'fa-solid'), '18A Cambey Way, Brentwood', 'Western Australia 6153, Perth', 'https://maps.google.com/?q=18A+Cambey+Way+Brentwood+WA+6153', True),
        ]),
        con('ct-row', [
            con('ct-formcard', [
                h('Send us a message', 'ct-form-h'),
                txt('<p>Fields marked * are required.</p>', 'ct-form-note'),
                {'id': uid('s'), 'elType': 'widget', 'widgetType': 'shortcode', 'settings': {'shortcode': '[contact-form-7 id="91" title="Contact page"]', '_css_classes': 'av-cf7'}, 'elements': []},
            ]),
            con('ct-side', [
                con('ct-map', [
                    {'id': uid('m'), 'elType': 'widget', 'widgetType': 'google_maps', 'settings': {'address': '18A Cambey Way, Brentwood WA 6153', 'zoom': {'unit': 'px', 'size': 15, 'sizes': []}, '_css_classes': 'ct-map-w'}, 'elements': []},
                    con('ct-map-l', [h('OFFICE', 'ct-map-l1'), h('18A Cambey Way, Brentwood WA 6153', 'ct-map-l2')]),
                ]),
                con('ct-list', [
                    row(('fas fa-phone-alt', 'fa-solid'), 'TELEPHONE (OFFICE)', '+61 (0) 8 9315 1521', 'tel:+61893151521'),
                    row(('fas fa-at', 'fa-solid'), 'E-MAIL', 'ausvacmining52@gmail.com', 'mailto:ausvacmining52@gmail.com'),
                    row(('fab fa-whatsapp', 'fa-brands'), 'WHATSAPP', '<span class="av-ct-wa-pre">Available on </span>+61 (0) 409 883 020', 'https://wa.me/61409883020', True),
                    row(('fab fa-skype', 'fa-brands'), 'SKYPE', 'krzysztof520825', 'skype:krzysztof520825?chat'),
                    row(('fab fa-linkedin-in', 'fa-brands'), 'LINKEDIN', 'Krzysztof (Kris) Biegaj', 'https://www.linkedin.com/in/krzysztof-kris-biegaj-45b96134?originalSubdomain=au', True),
                ]),
            ]),
        ]),
    ]),
], tag='section', _element_id='form')

root = {'id': uid('r'), 'elType': 'container', 'isInner': False,
        'settings': {'content_width': 'full', 'flex_direction': 'column', 'css_classes': 'av-page av-page--contact av-native',
                     'padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True},
                     'flex_gap': {'column': '0', 'row': '0', 'unit': 'px', 'isLinked': True}},
        'elements': [hero, main]}
json.dump([root], open(os.path.join(HERE, 'data.json'), 'w', encoding='utf8'), ensure_ascii=False)
def count(e, c):
    if e['elType'] == 'widget': c[e['widgetType']] = c.get(e['widgetType'], 0) + 1
    for k in e.get('elements', []): count(k, c)
    return c
print(count(root, {}))
