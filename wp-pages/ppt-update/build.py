# Writes spec.json (literal edits with exact counts) for the live deploy and
# applies the Services edits to the repo copy of the page.
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import content as C
spec = {'posts': {}}
for post, wids in C.EDITS.items():
    for wid, eds in wids.items():
        el, key = (wid.split(':') + ['html'])[:2]
        for o, n, c in eds:
            spec['posts'].setdefault(str(post), []).append({'el': el, 'key': key, 'old': o, 'new': n, 'n': c})
json.dump(spec, open(os.path.join(HERE, 'spec.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
p = os.path.join(HERE, '..', 'pages', 'services.json')
d = json.load(open(p, encoding='utf8')); data = json.loads(d['meta']['_elementor_data'])
def walk(es):
    for e in es:
        for ed in spec['posts']['76']:
            if e['id'] == ed['el']:
                h = e['settings'][ed['key']]
                assert h.count(ed['old']) == ed['n'], (ed['el'], ed['old'][:50])
                e['settings'][ed['key']] = h.replace(ed['old'], ed['new'])
        walk(e.get('elements', []))
walk(data)
d['meta']['_elementor_data'] = json.dumps(data, ensure_ascii=False)
open(p, 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False))
print('edits', sum(len(v) for v in spec['posts'].values()))
