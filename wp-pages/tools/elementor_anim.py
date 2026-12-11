# Turns the build scripts' animation markers into Elementor's own Entrance
# Animation settings (Advanced > Motion Effects), so each animation shows in
# the editor and can be changed or removed per element.
#   av-reveal      -> Fade In Up
#   av-reveal-img  -> Zoom In (photos)
# Speed is "Fast" (0.75 s, the design's fade-in). Siblings that animate
# together (cards in a row, list rows) get a 100 ms stagger, capped at 400 ms.
# The marker classes are removed, so ausvac-pages.js no longer animates these
# elements itself (no double animation).

MARKERS = {'av-reveal': 'fadeInUp', 'av-reveal-img': 'zoomIn'}


def _cls_key(el):
    return 'css_classes' if el['elType'] == 'container' else '_css_classes'


def _marker(el):
    toks = (el.get('settings', {}).get(_cls_key(el)) or '').split()
    for m in ('av-reveal-img', 'av-reveal'):
        if m in toks:
            return m
    return None


def _apply(el, anim, delay):
    s = el['settings']
    k = _cls_key(el)
    s[k] = ' '.join(t for t in s[k].split() if t not in MARKERS)
    if el['elType'] == 'container':
        s['animation'] = anim
        s['animation_duration'] = 'fast'
        if delay:
            s['animation_delay'] = delay
    else:
        s['_animation'] = anim
        s['animation_duration'] = 'fast'
        if delay:
            s['_animation_delay'] = delay


def convert(el):
    """Walk the tree; returns the number of elements converted."""
    n = 0
    i = 0
    for kid in el.get('elements', []):
        m = _marker(kid)
        if m:
            _apply(kid, MARKERS[m], min(i, 4) * 100)
            i += 1
            n += 1
        n += convert(kid)
    return n
