# Builds the Home slideshow widget (Kris's presentation as the start of the site)
# and spec.json for the live deploy. Frame 1: Kalgoorlie Mining Expo 2003 photo;
# frames 2-15: his slides 3-16 (slide 1 = the section title, slide 2 = the Expo
# photo, slide 17 = appendix of PowerPoint-only file icons).
import json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
UP = 'https://ausvac-mining.wsdfy.com/wp-content/uploads/'
SL = UP + 'ausvac-slides/'
EXPO = UP + 'ausvac-client/kris-biegaj-kalgoorlie-expo-2003-large.jpg'
PPTX = UP + 'ausvac-docs/ausvac-mine-floor-material-recovery-presentation.pptx'
TITLES = {3: 'Suction hose, UG nickel mine, Kambalda 2007', 4: 'UG nickel mine, Kambalda area, 2007', 5: 'Introduction',
          6: 'Mine floor vacuuming technology', 7: 'Mining project stages', 8: 'Mining – what is being missed',
          9: 'Mine floor cleaning/vacuuming should become part of the mining cycle', 10: 'Vacuuming technology/productivity development',
          11: 'Summary of the eight gold & nickel projects 2003 – 2011', 12: 'Mine floor sample in new in-stope decline',
          13: 'Extra additional revenue from mine floor vacuuming', 14: 'Extra monthly and annual revenue (chart)',
          15: 'Extra revenue & vacuuming costs calculation', 16: 'Evaluation of broken floor stocks – operating mines'}
N = 1 + len(TITLES)

frames = ['<figure class="avs-f is-on" data-i="0"><img src="' + EXPO + '" alt="Krzysztof (Kris) Biegaj sitting on the Ausvac Mining PL Mobile Supersucker, Kalgoorlie Mining Expo 2003" class="avs-photo" fetchpriority="high" decoding="async" data-no-lazy="1">'
          '<figcaption class="avs-cap"><b>KALGOORLIE MINING EXPO · 23 10 2003</b>Krzysztof (Kris) Biegaj with the Ausvac Mining PL Mobile Supersucker, Western Australia</figcaption></figure>']
thumbs = ['<button type="button" class="avs-t is-on" data-i="0" aria-label="Slide 1: Kalgoorlie Mining Expo 2003"><img src="' + SL + 'thumb-expo.jpg" alt="" loading="lazy" data-no-lazy="1"></button>']
for k, (n, t) in enumerate(sorted(TITLES.items()), start=1):
    s = '%02d' % n
    frames.append('<figure class="avs-f" data-i="%d"><img data-src="%sslide-%s.jpg" data-srcset="%sslide-%s-800.jpg 800w, %sslide-%s.jpg 1561w" alt="Slide %d: %s" decoding="async" data-no-lazy="1"></figure>' % (k, SL, s, SL, s, SL, s, k + 1, t))
    thumbs.append('<button type="button" class="avs-t" data-i="%d" aria-label="Slide %d: %s"><img src="%sthumb-%s.jpg" alt="" loading="lazy" data-no-lazy="1"></button>' % (k, k + 1, t, SL, s))

CSS = '''
#av-slides{padding:0!important;gap:0!important}
#av-slides .elementor-widget-html,#av-slides .elementor-widget-container{width:100%}
.avs{position:relative;background:#1E2622;color:#fff;padding:112px 0 clamp(96px,9vw,128px)}
.avs::after{content:"";position:absolute;left:0;bottom:-1px;width:100%;height:var(--av-tear-h,48px);background:var(--av-tear-grey) center bottom/100% 100% no-repeat;pointer-events:none;z-index:4}
.avs-in{width:min(1100px,calc(100% - 2*clamp(20px,4vw,40px)),max(660px,calc((100vh - 300px)*1.4454)));margin:0 auto;display:grid;gap:22px}
.avs-stage{position:relative;aspect-ratio:1561/1080;background:#F7EFD8;overflow:hidden;box-shadow:rgba(0,0,0,.35) 0 30px 70px;outline:none;cursor:zoom-in}
.avs-f{position:absolute;inset:0;margin:0;opacity:0;visibility:hidden;transition:opacity .35s ease,visibility 0s .35s}
.avs-f.is-on{opacity:1;visibility:visible;transition:opacity .35s ease}
.avs-f img{position:absolute;inset:0;width:100%!important;height:100%!important;max-width:none!important;object-fit:contain;display:block}
.avs-f img.avs-photo{object-fit:cover;object-position:38% 62%}
.avs-cap{position:absolute;right:16px;bottom:16px;background:rgba(20,26,23,.68);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.18);padding:11px 15px;max-width:360px;font-size:12px;line-height:1.5;color:#fff}
.avs-cap b{display:block;color:#FEC306;font-size:10px;letter-spacing:.2em;margin-bottom:2px}
.avs-zoom{position:absolute;top:12px;right:12px;z-index:3;width:40px;height:40px;border-radius:50%;border:0;background:rgba(20,26,23,.62);color:#fff;font-size:17px;line-height:1;cursor:pointer;display:grid;place-items:center;padding:0}
.avs-bar{display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-areas:"txt ctl" "txt dl";gap:14px 40px;align-items:start}
.avs-ctl{grid-area:ctl;display:flex;align-items:center;justify-content:flex-end;gap:18px}
.avs-cnt{font-size:13px;font-weight:600;letter-spacing:.14em;color:rgba(255,255,255,.55);white-space:nowrap}.avs-cnt b{color:#fff;font-weight:700}
.avs-arr{display:flex;gap:10px}
.avs-arr button{width:52px;height:52px;border-radius:50%;border:1.5px solid rgba(255,255,255,.55);background:transparent;color:#fff;font-size:19px;line-height:1;cursor:pointer;padding:0;display:grid;place-items:center;transition:background .2s,border-color .2s}
.avs-arr button.avs-next{background:#FEC306;border-color:#FEC306;color:#1E2622}
.avs-arr button:hover{border-color:#FEC306}
.avs-txt{grid-area:txt;display:grid;gap:10px;min-width:0}
.avs-eb{display:flex;align-items:center;gap:14px;font-size:12px;font-weight:600;letter-spacing:.24em;color:#FEC306}.avs-eb:before{content:"";width:40px;height:2px;background:#FEC306;flex-shrink:0}
.avs h1.avs-h1{margin:0;font-family:Poppins,sans-serif;font-size:clamp(26px,2.6vw,36px);line-height:1.12;font-weight:700;color:#fff;text-wrap:balance;max-width:24ch}
.avs-by{margin:0;font-size:12px;line-height:1.65;color:rgba(255,255,255,.62);max-width:70ch}
.avs-dl{grid-area:dl;justify-self:end;display:flex;align-items:center;gap:12px;background:#FEC306;color:#1E2622!important;text-decoration:none!important;padding:13px 18px;font-size:11px;font-weight:700;letter-spacing:.16em;line-height:1.3}
.avs-dl small{display:block;font-size:10px;font-weight:500;letter-spacing:.04em;opacity:.75}
.avs-th{display:flex;gap:10px;overflow-x:auto;padding-bottom:6px;scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.3) transparent}
.avs-t{flex:0 0 112px;padding:0;border:2px solid transparent;background:none;cursor:pointer;opacity:.55;transition:opacity .2s,border-color .2s;line-height:0}
.avs-t img{width:100%!important;height:auto!important;aspect-ratio:1561/1080;object-fit:cover;display:block}
.avs-t.is-on{border-color:#FEC306;opacity:1}.avs-t:hover{opacity:1}
.avs-lb{position:fixed;inset:0;z-index:9999;background:rgba(10,14,12,.95);display:grid;place-items:center}
.avs-lb[hidden]{display:none}
.avs-lb img{max-width:96vw;max-height:84vh;width:auto!important;height:auto!important;object-fit:contain;background:#F7EFD8}
.avs-lb-x{position:absolute;top:14px;right:14px;width:46px;height:46px;border-radius:50%;border:1.5px solid rgba(255,255,255,.6);background:transparent;color:#fff;font-size:24px;cursor:pointer;padding:0}
.avs-lb-nav{position:absolute;bottom:18px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;color:#fff;font-size:13px;letter-spacing:.14em}
.avs-lb-nav button{width:48px;height:48px;border-radius:50%;border:1.5px solid rgba(255,255,255,.6);background:transparent;color:#fff;font-size:18px;cursor:pointer;padding:0}
@media (max-width:767px){
 .avs{padding-top:82px}
 .avs-in{width:100%;gap:16px}
 .avs-stage{box-shadow:none}
 .avs-cap{left:10px;right:10px;bottom:10px;max-width:none;padding:7px 10px;font-size:10.5px}
 .avs-bar,.avs-th{padding:0 20px}
 .avs-bar{grid-template-columns:1fr;grid-template-areas:"ctl" "txt" "dl";gap:16px}
 .avs-ctl{justify-content:space-between}
 .avs-dl{justify-self:start}
 .avs-t{flex-basis:92px}
}
@media (prefers-reduced-motion:reduce){.avs-f,.avs-f.is-on{transition:none}}
'''

JS = '''
(function(){var r=document.getElementById('avs');if(!r||r.dataset.ready)return;r.dataset.ready='1';
var F=r.querySelectorAll('.avs-f'),T=r.querySelectorAll('.avs-t'),n=F.length,cur=0,st=r.querySelector('.avs-stage'),cnt=r.querySelector('.avs-cnt b'),lb=r.querySelector('.avs-lb'),li=lb.querySelector('img'),lc=lb.querySelector('.avs-lb-c');
function load(i){var f=F[(i+n)%n],im=f&&f.querySelector('img[data-src]');if(im){im.sizes='(max-width: 767px) 100vw, 1100px';im.srcset=im.dataset.srcset;im.src=im.dataset.src;im.removeAttribute('data-src');}}
function pad(i){return (i<9?'0':'')+(i+1);}
function go(i){cur=(i+n)%n;load(cur);load(cur+1);load(cur-1);
 for(var k=0;k<n;k++){F[k].classList.toggle('is-on',k===cur);T[k].classList.toggle('is-on',k===cur);}
 cnt.textContent=pad(cur);var t=T[cur],th=t.parentNode;th.scrollTo({left:t.offsetLeft-th.clientWidth/2+t.clientWidth/2,behavior:'smooth'});
 if(!lb.hidden)show();}
function show(){var im=F[cur].querySelector('img');li.src=im.currentSrc||im.src;li.alt=im.alt;lc.textContent=pad(cur)+' / '+n;}
r.querySelector('.avs-prev').onclick=function(){go(cur-1)};r.querySelector('.avs-next').onclick=function(){go(cur+1)};
[].forEach.call(T,function(t){t.onclick=function(){go(+t.dataset.i)}});
function open(){show();lb.hidden=false;document.documentElement.style.overflow='hidden';}
function close(){lb.hidden=true;document.documentElement.style.overflow='';}
st.onclick=open;lb.querySelector('.avs-lb-x').onclick=close;lb.querySelector('.avs-lb-p').onclick=function(){go(cur-1)};lb.querySelector('.avs-lb-n').onclick=function(){go(cur+1)};
lb.onclick=function(e){if(e.target===lb)close();};
st.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){go(cur+1);e.preventDefault();}if(e.key==='ArrowLeft'){go(cur-1);e.preventDefault();}if(e.key==='Enter')open();});
document.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')go(cur+1);if(e.key==='ArrowLeft')go(cur-1);});
function swipe(el){var x0=null,y0=null,moved=false;el.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;y0=e.touches[0].clientY;moved=false;},{passive:true});
 el.addEventListener('touchmove',function(){moved=true;},{passive:true});
 el.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)){go(cur+(dx<0?1:-1));e.preventDefault();}x0=null;});}
swipe(st);swipe(lb);
st.addEventListener('click',function(e){if(e.defaultPrevented)e.stopPropagation();},true);
load(1);})();
'''

HTML = ('<style>' + ' '.join(CSS.split()) + '</style>'
        '<section class="avs" id="avs" aria-label="Presentation by Kris Biegaj"><div class="avs-in">'
        '<div class="avs-stage" tabindex="0" aria-label="Presentation slides. Use the arrow keys to move, Enter to enlarge.">' + ''.join(frames) +
        '<button type="button" class="avs-zoom" aria-label="Enlarge slide" tabindex="-1">&#10530;</button></div>'
        '<div class="avs-bar"><div class="avs-ctl"><span class="avs-cnt"><b>01</b> / %d</span><div class="avs-arr"><button type="button" class="avs-prev" aria-label="Previous slide">&larr;</button><button type="button" class="avs-next" aria-label="Next slide">&rarr;</button></div></div>' % N +
        '<div class="avs-txt"><div class="avs-eb">THE PRESENTATION · AUSVAC MINING PL</div><h1 class="avs-h1">Mine Floor Material Recovery Should Become Part of Life of Mine Plan</h1>'
        '<p class="avs-by">By Krzysztof (Kris) Biegaj FAusIMM, Ausvac Mining Pty Ltd · Co-author Prof. Dr Simon C Dominy FAusIMM (CP), Camborne School of Mines, University of Exeter · Au &amp; Ni prices 13 08 2026</p></div>'
        '<a class="avs-dl" href="' + PPTX + '" download>&darr; <span>DOWNLOAD POWERPOINT<small>.pptx · 9.9 MB · includes the Excel calculations</small></span></a></div>'
        '<div class="avs-th" aria-label="All slides">' + ''.join(thumbs) + '</div></div>'
        '<div class="avs-lb" hidden role="dialog" aria-label="Enlarged slide"><img alt=""><button type="button" class="avs-lb-x" aria-label="Close">&times;</button>'
        '<div class="avs-lb-nav"><button type="button" class="avs-lb-p" aria-label="Previous slide">&larr;</button><span class="avs-lb-c"></span><button type="button" class="avs-lb-n" aria-label="Next slide">&rarr;</button></div></div>'
        '</section><script>' + ' '.join(JS.split('\n')) + '</script>')
open(os.path.join(HERE, 'slides.html'), 'w', encoding='utf8').write(HTML)

files = sorted(f for f in os.listdir(os.path.join(HERE, '..', 'assets', 'slides')))
import hashlib
spec = {'widget_html': HTML, 'remove': ['avhero', 'avload'], 'insert_id': 'avslides', 'widget_id': 'avslidesh',
        'files': [[f, hashlib.sha1(open(os.path.join(HERE, '..', 'assets', 'slides', f), 'rb').read()).hexdigest()] for f in files]}
json.dump(spec, open(os.path.join(HERE, 'spec.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('html', len(HTML), 'frames', N, 'files', len(files))
