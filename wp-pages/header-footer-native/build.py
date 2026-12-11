# Header (elementor-hf 37) and footer (elementor-hf 38): the contact lines that
# lived in HTML widgets become native Heading widgets with links.
#   header: phone number (the round phone icon is drawn by CSS)
#   footer: address, phone, email inside a container
# The header badge's dirt/pile/excavator animation stays an HTML widget: it is
# decorative (no text or links) and is driven by ausvac-home.js.
# Styling: header-footer-native.css (classes prefixed hn-). Writes header.json, footer.json.
import json, os, re, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
_n = [0]
def uid(tag):
    _n[0] += 1
    return hashlib.md5(('hf-%s-%d' % (tag, _n[0])).encode()).hexdigest()[:7]
def h(title, cls, url=None):
    s = {'title': title, 'header_size': 'div', '_css_classes': cls}
    if url: s['link'] = {'url': url, 'is_external': '', 'nofollow': ''}
    return {'id': uid('h'), 'elType': 'widget', 'widgetType': 'heading', 'settings': s, 'elements': []}
def con(cls, kids):
    return {'id': uid('c'), 'elType': 'container', 'isInner': True, 'elements': kids,
            'settings': {'content_width': 'full', 'css_classes': cls,
                         'padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True}}}
def load(n): return json.load(open(os.path.join(HERE, 'live-%s.json' % n)))
def swap(tree, wid, new):
    for e in tree:
        kids = e.get('elements', [])
        for i, k in enumerate(kids):
            if k['id'] == wid:
                assert k.get('widgetType') == 'html'
                kids[i] = new; return True
        if swap(kids, wid, new): return True
    return False

hd = load('header')
src = json.dumps(hd)
m = re.search(r'av-phone\\" href=\\"([^\\]+)\\"><span class=\\"av-phone-i\\">[^<]*</span>([^<]+)</a>', src)
assert swap(hd, 'avhdrp', h(m.group(2), 'hn-phone', m.group(1)))

ft = load('footer')
fc = [e for e in ft[0]['elements'] if e['id'] == 'avfc'][0]['settings']['html']
addr = re.search(r'<span>(.*?)</span>', fc).group(1)
links = re.findall(r'<a href="([^"]+)">(.*?)</a>', fc)
assert swap(ft, 'avfc', con('hn-fcontact', [h(addr, 'hn-faddr')] + [h(t, 'hn-flink', u) for u, t in links]))

for n, t in (('header', hd), ('footer', ft)):
    json.dump(t, open(os.path.join(HERE, n + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print(m.groups(), links, addr)

# preview page: new header + the Home native preview content + new footer; the
# marker class hides the site's own (UAE) header and footer on that page only
import copy
ph = copy.deepcopy(hd); ph[0]['settings']['css_classes'] = 'hn-hf-preview'
home = json.load(open(os.path.join(HERE, '..', 'home-native', 'data.json')))
json.dump(ph + home + ft, open(os.path.join(HERE, 'preview.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
