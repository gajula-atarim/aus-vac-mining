# Version 2 of the Home start (1 Dec 2026): split hero with Kris at the Kalgoorlie
# Mining Expo 2003 (the approved design), then his slides 3-16 in a slideshow
# right below it. Replaces the html of widget avslidesh.
import json, os, sys, hashlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
UP = 'https://ausvac-mining.wsdfy.com/wp-content/uploads/'
SL = UP + 'ausvac-slides/'
EXPO = UP + 'ausvac-client/kris-biegaj-kalgoorlie-expo-2003-enhanced.jpg'
PPTX = UP + 'ausvac-docs/ausvac-mine-floor-material-recovery-presentation.pptx'
TITLES = {3: 'Suction hose, UG nickel mine, Kambalda 2007', 4: 'UG nickel mine, Kambalda area, 2007', 5: 'Introduction',
          6: 'Mine floor vacuuming technology', 7: 'Mining project stages', 8: 'Mining – what is being missed',
          9: 'Mine floor cleaning/vacuuming should become part of the mining cycle', 10: 'Vacuuming technology/productivity development',
          11: 'Summary of the eight gold & nickel projects 2003 – 2011', 12: 'Mine floor sample in new in-stope decline',
          13: 'Extra additional revenue from mine floor vacuuming', 14: 'Extra monthly and annual revenue (chart)',
          15: 'Extra revenue & vacuuming costs calculation', 16: 'Evaluation of broken floor stocks – operating mines'}
N = len(TITLES)
frames, thumbs = [], []
for k, (n, t) in enumerate(sorted(TITLES.items())):
    s = '%02d' % n
    src = ('src="%sslide-%s-800.jpg" srcset="%sslide-%s-800.jpg 800w, %sslide-%s.jpg 1561w" sizes="(max-width: 767px) 100vw, 1100px"' % (SL, s, SL, s, SL, s)) if k == 0 else \
          ('data-src="%sslide-%s.jpg" data-srcset="%sslide-%s-800.jpg 800w, %sslide-%s.jpg 1561w"' % (SL, s, SL, s, SL, s))
    frames.append('<figure class="avs-f%s" data-i="%d"><img %s alt="Slide %d of the presentation: %s" decoding="async" data-no-lazy="1"></figure>' % (' is-on' if k == 0 else '', k, src, n, t))
    thumbs.append('<button type="button" class="avs-t%s" data-i="%d" aria-label="Slide %d: %s"><img src="%sthumb-%s.jpg" alt="" loading="lazy" data-no-lazy="1"></button>' % (' is-on' if k == 0 else '', k, n, t, SL, s))

CSS = '''
#av-slides{padding:0!important;gap:0!important}
#av-slides .elementor-widget-html,#av-slides .elementor-widget-container{width:100%}
.avh{position:relative;min-height:min(100vh,880px);display:grid;grid-template-columns:minmax(0,46fr) minmax(0,54fr);background:#1E2622;color:#fff;overflow:hidden}
.avh-copy{position:relative;z-index:2;display:grid;align-content:center;gap:22px;padding:150px clamp(32px,4vw,56px) 130px calc(max(0px,(100vw - 1100px)/2) + 72px);background:linear-gradient(90deg,#1E2622 0%,#1E2622 80%,rgba(30,38,34,0) 100%);margin-right:-120px}
.avh-eb,.avp-eb{display:flex;align-items:center;gap:14px;font-size:12px;font-weight:600;letter-spacing:.24em;color:#FEC306}
.avh-eb:before,.avp-eb:before{content:"";width:40px;height:2px;background:currentColor;flex-shrink:0}
.avh h1.avh-h1{margin:0;font-family:Poppins,sans-serif;font-size:clamp(32px,3.2vw,48px);line-height:1.08;font-weight:700;letter-spacing:-.01em;max-width:13ch;color:#fff;text-wrap:balance}
.avh-p{margin:0;font-size:15px;line-height:1.75;color:rgba(255,255,255,.82);max-width:46ch}
.avh-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:4px}
.avh-b1{background:#FEC306;color:#1E2622!important;font-size:11px;font-weight:700;letter-spacing:.18em;padding:16px 22px;text-decoration:none!important}
.avh-b2{border:1.5px solid rgba(255,255,255,.7);color:#fff!important;font-size:11px;font-weight:700;letter-spacing:.18em;padding:14.5px 20px;text-decoration:none!important}
.avh-b1:hover{background:#fff}.avh-b2:hover{border-color:#FEC306;color:#FEC306!important}
.avh-by{font-size:12px;line-height:1.6;color:rgba(255,255,255,.6);border-top:1px solid rgba(255,255,255,.14);padding-top:14px;max-width:52ch}
.avh-ph{position:relative}
.avh-ph img{position:absolute;inset:0;width:100%!important;height:100%!important;max-width:none!important;object-fit:cover;object-position:34% 60%}
.avh-ph:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,26,23,.82) 0%,rgba(20,26,23,.35) 22%,rgba(20,26,23,0) 40%),linear-gradient(90deg,rgba(30,38,34,.55) 0%,rgba(30,38,34,0) 30%);pointer-events:none}
.avh-cap{position:absolute;right:clamp(16px,3vw,40px);bottom:90px;z-index:3;background:rgba(20,26,23,.62);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.18);padding:12px 16px;max-width:340px;font-size:12px;line-height:1.5;color:#fff;font-style:normal}
.avh-cap b{display:block;color:#FEC306;font-size:10px;letter-spacing:.2em;margin-bottom:2px}
.avh-wave{position:absolute;left:0;bottom:-1px;width:100%;height:60px;z-index:4;display:block}
.avp{position:relative;background:#F4F5F2;color:#1E2622;padding:clamp(64px,7vw,100px) 0 clamp(110px,11vw,150px);scroll-margin-top:20px}
.avp::after{content:"";position:absolute;left:0;bottom:-1px;width:100%;height:var(--av-tear-h,48px);background:var(--av-tear-grey) center bottom/100% 100% no-repeat;pointer-events:none;z-index:4}
.avp-in{width:min(1100px,calc(100% - 2*clamp(20px,4vw,40px)));margin:0 auto;display:grid;gap:24px}
.avp-hd{display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:16px 40px}
.avp-eb{color:#2B5C04}
.avp h2.avp-h2{margin:10px 0 0;font-family:Poppins,sans-serif;font-size:clamp(26px,3.2vw,42px);line-height:1.1;font-weight:700;max-width:22ch;color:#1E2622;text-wrap:balance}
.avp-dl{display:flex;align-items:center;gap:12px;background:#1E2622;color:#fff!important;text-decoration:none!important;padding:14px 18px;font-size:11px;font-weight:700;letter-spacing:.16em;line-height:1.3}
.avp-dl small{display:block;font-size:10px;font-weight:500;letter-spacing:.05em;color:rgba(255,255,255,.62)}
.avs-stage{position:relative;aspect-ratio:1561/1080;background:#F7EFD8;overflow:hidden;box-shadow:rgba(20,26,23,.14) 0 30px 60px;border:1px solid #E2E5DF;outline:none;cursor:zoom-in}
.avs-f{position:absolute;inset:0;margin:0;opacity:0;visibility:hidden;transition:opacity .35s ease,visibility 0s .35s}
.avs-f.is-on{opacity:1;visibility:visible;transition:opacity .35s ease}
.avs-f img{position:absolute;inset:0;width:100%!important;height:100%!important;max-width:none!important;object-fit:contain;display:block}
.avs-zoom{position:absolute;top:12px;right:12px;z-index:3;width:40px;height:40px;border-radius:50%;border:0;background:rgba(20,26,23,.62);color:#fff;font-size:17px;line-height:1;cursor:pointer;display:grid;place-items:center;padding:0}
.avs-bar{display:flex;align-items:center;justify-content:space-between;gap:16px}
.avs-cnt{font-size:13px;font-weight:700;letter-spacing:.14em;color:#9AA19C;white-space:nowrap}.avs-cnt b{color:#1E2622}
.avs-hint{font-size:12px;color:#6B7268}
.avs-arr{display:flex;gap:10px}
.avs-arr button{width:50px;height:50px;border-radius:50%;border:1.5px solid #1E2622;background:#fff;color:#1E2622;font-size:19px;line-height:1;cursor:pointer;padding:0;display:grid;place-items:center}
.avs-arr button.avs-next{background:#FEC306;border-color:#FEC306}
.avs-th{display:flex;gap:10px;overflow-x:auto;padding-bottom:6px;scrollbar-width:thin}
.avs-t{flex:0 0 120px;padding:0;border:2px solid transparent;background:none;cursor:pointer;opacity:.6;transition:opacity .2s,border-color .2s;line-height:0}
.avs-t img{width:100%!important;height:auto!important;aspect-ratio:1561/1080;object-fit:cover;display:block}
.avs-t.is-on{border-color:#FEC306;opacity:1}.avs-t:hover{opacity:1}
.avs-lb{position:fixed;inset:0;z-index:9999;background:rgba(10,14,12,.95);display:grid;place-items:center}
.avs-lb[hidden]{display:none}
.avs-lb img{max-width:96vw;max-height:84vh;width:auto!important;height:auto!important;object-fit:contain;background:#F7EFD8}
.avs-lb-x{position:absolute;top:14px;right:14px;width:46px;height:46px;border-radius:50%;border:1.5px solid rgba(255,255,255,.6);background:transparent;color:#fff;font-size:24px;cursor:pointer;padding:0}
.avs-lb-nav{position:absolute;bottom:18px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;color:#fff;font-size:13px;letter-spacing:.14em}
.avs-lb-nav button{width:48px;height:48px;border-radius:50%;border:1.5px solid rgba(255,255,255,.6);background:transparent;color:#fff;font-size:18px;cursor:pointer;padding:0}
@media (max-width:1023px){
 .avh{grid-template-columns:1fr;min-height:0}
 .avh{padding-top:84px}
 .avh-ph{order:-1;height:min(96vw,560px)}
 .avh-ph img{object-position:40% 58%}
 .avh-ph:after{background:linear-gradient(180deg,rgba(30,38,34,.35) 0%,rgba(30,38,34,0) 18%,rgba(30,38,34,0) 82%,rgba(30,38,34,.55) 100%)}
 .avh-cap{order:0;position:relative;right:auto;bottom:auto;top:auto;left:auto;margin:14px clamp(20px,4vw,40px) 0;max-width:none;padding:0 0 0 12px;background:none;border:0;border-left:2px solid #FEC306;-webkit-backdrop-filter:none;backdrop-filter:none;font-size:12px;color:rgba(255,255,255,.8)}
 .avh-copy{order:1;margin:0;padding:28px clamp(20px,4vw,40px) 96px;background:#1E2622}
}
@media (max-width:767px){
 .avs-hint{display:none}
 .avs-t{flex-basis:96px}
 .avp-in{width:calc(100% - 40px)}
}
@media (prefers-reduced-motion:reduce){.avs-f,.avs-f.is-on{transition:none}}
'''

JS = '''
(function(){var r=document.getElementById('av-presentation');if(!r||r.dataset.ready)return;r.dataset.ready='1';
var F=r.querySelectorAll('.avs-f'),T=r.querySelectorAll('.avs-t'),n=F.length,cur=0,st=r.querySelector('.avs-stage'),cnt=r.querySelector('.avs-cnt b'),lb=r.querySelector('.avs-lb'),li=lb.querySelector('img'),lc=lb.querySelector('.avs-lb-c');
function load(i){var f=F[(i+n)%n],im=f&&f.querySelector('img[data-src]');if(im){im.sizes='(max-width: 767px) 100vw, 1100px';im.srcset=im.dataset.srcset;im.src=im.dataset.src;im.removeAttribute('data-src');}}
function pad(i){return (i<9?'0':'')+(i+1);}
function go(i){cur=(i+n)%n;load(cur);load(cur+1);load(cur-1);
 for(var k=0;k<n;k++){F[k].classList.toggle('is-on',k===cur);T[k].classList.toggle('is-on',k===cur);}
 cnt.textContent=pad(cur);var t=T[cur],th=t.parentNode;th.scrollTo({left:t.offsetLeft-th.offsetLeft-th.clientWidth/2+t.clientWidth/2,behavior:'smooth'});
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
function swipe(el){var x0=null,y0=null;el.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;y0=e.touches[0].clientY;},{passive:true});
 el.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)){go(cur+(dx<0?1:-1));e.preventDefault();}x0=null;});}
swipe(st);swipe(lb);load(1);})();
'''

WAVE = '<svg class="avh-wave" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0,60 L0,30 C60,22 120,36 200,28 C300,18 380,34 480,30 C600,24 680,38 800,30 C920,22 1000,36 1120,28 C1240,20 1320,34 1440,26 L1440,60 Z" fill="#F4F5F2"/></svg>'
HTML = ('<style>' + ' '.join(CSS.split()) + '</style>'
  '<section class="avh" aria-label="Ausvac Mining Pty Ltd">'
  '<div class="avh-copy"><div class="avh-eb">AUSVAC MINING PL · MOBILE SUPERSUCKER</div>'
  '<h1 class="avh-h1">Mine Floor Material Recovery Should Become Part of Life of Mine Plan</h1>'
  '<p class="avh-p">Billions of Dollars have been, and continue to be wasted due to the lack of legislation for the recovery of already broken ore left behind on mine floors – never to be recovered.</p>'
  '<div class="avh-btns"><a class="avh-b1" href="#av-presentation">VIEW THE PRESENTATION &darr;</a><a class="avh-b2" href="' + PPTX + '" download>DOWNLOAD POWERPOINT</a></div>'
  '<div class="avh-by">By Krzysztof (Kris) Biegaj FAusIMM, Ausvac Mining Pty Ltd · Co-author Prof. Dr Simon C Dominy FAusIMM (CP), Camborne School of Mines, University of Exeter</div></div>'
  '<div class="avh-ph"><img src="' + EXPO + '" alt="Krzysztof (Kris) Biegaj sitting on the Ausvac Mining PL Mobile Supersucker at the Kalgoorlie Mining Expo 2003" fetchpriority="high" decoding="async" data-no-lazy="1"></div>'
  '<div class="avh-cap"><b>KALGOORLIE MINING EXPO · 23 10 2003</b>Krzysztof (Kris) Biegaj with the Ausvac Mining PL Mobile Supersucker, Western Australia</div>'
  + WAVE + '</section>'
  '<section class="avp" id="av-presentation" aria-label="The presentation"><div class="avp-in">'
  '<div class="avp-hd"><div><div class="avp-eb">PRESENTATION BY KRIS BIEGAJ FAusIMM</div><h2 class="avp-h2">Why Mine Floor Material Recovery Matters</h2></div>' +
  '</div>'
  '<div class="avs-stage" tabindex="0" aria-label="Presentation slides. Use the arrow keys to move, Enter to enlarge.">' + ''.join(frames) +
  '<button type="button" class="avs-zoom" aria-label="Enlarge slide" tabindex="-1">&#10530;</button></div>'
  '<div class="avs-bar"><span class="avs-cnt"><b>01</b> / %d</span><span class="avs-hint">Swipe, use the arrows or tap a slide below · tap the slide to enlarge</span>' % N +
  '<div class="avs-arr"><button type="button" class="avs-prev" aria-label="Previous slide">&larr;</button><button type="button" class="avs-next" aria-label="Next slide">&rarr;</button></div></div>'
  '<div class="avs-th" aria-label="All slides">' + ''.join(thumbs) + '</div></div>'
  '<div class="avs-lb" hidden role="dialog" aria-label="Enlarged slide"><img alt=""><button type="button" class="avs-lb-x" aria-label="Close">&times;</button>'
  '<div class="avs-lb-nav"><button type="button" class="avs-lb-p" aria-label="Previous slide">&larr;</button><span class="avs-lb-c"></span><button type="button" class="avs-lb-n" aria-label="Next slide">&rarr;</button></div></div>'
  '</section><script>' + ' '.join(JS.split('\n')) + '</script>')
open(os.path.join(HERE, 'slides2.html'), 'w', encoding='utf8').write(HTML)
old = json.load(open(os.path.join(HERE, 'spec.json'), encoding='utf8'))['widget_html']
spec = {'widget_id': 'avslidesh', 'old_sha1': hashlib.sha1(old.encode('utf8')).hexdigest(), 'html': HTML}
json.dump(spec, open(os.path.join(HERE, 'spec2.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('html', len(HTML), 'slides', N)
