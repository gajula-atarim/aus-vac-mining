/* Ausvac: "Read the full story" opens the story in a popup instead of
   expanding it inline. Intercepts the button click before the inline toggle
   in ausvac-home.js sees it. */
(function () {
  'use strict';

  var modal = null;
  var trigger = null;

  function build() {
    /* .av-story-body is the old HTML-widget paragraph; .hn-story-body the native
       Text Editor widget (Home native build), whose paragraphs are copied over */
    var src = document.querySelector('.av-story-body, .hn-story-body');
    if (!src) { return null; }
    var paras = src.querySelectorAll('p');

    var titleEl = document.querySelector('#av-history-title .elementor-heading-title, #av-history-title');
    var title = titleEl ? titleEl.textContent.trim() : 'Our Story';

    var d = document.createElement('dialog');
    d.className = 'av-story-modal';
    d.setAttribute('aria-labelledby', 'av-story-modal-title');
    d.innerHTML =
      '<div class="av-story-modal__box" role="document">' +
        '<button type="button" class="av-story-modal__close" aria-label="Close">&times;</button>' +
        '<div class="av-story-modal__eyebrow">OUR STORY</div>' +
        '<h3 id="av-story-modal-title" class="av-story-modal__title"></h3>' +
        '<div class="av-story-modal__text"><p></p></div>' +
      '</div>';
    d.querySelector('.av-story-modal__title').textContent = title;
    if (paras.length) {
      d.querySelector('.av-story-modal__text').innerHTML =
        Array.prototype.map.call(paras, function (p) { return '<p>' + p.innerHTML + '</p>'; }).join('');
    } else {
      d.querySelector('.av-story-modal__text p').innerHTML = src.innerHTML;
    }

    d.querySelector('.av-story-modal__close').addEventListener('click', function () { close(); });
    /* the dialog fills the viewport; a click on it outside the box is a backdrop click */
    d.addEventListener('click', function (e) { if (e.target === d) { close(); } });
    d.addEventListener('close', cleanup);
    d.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && typeof d.showModal !== 'function') { close(); }
    });

    document.body.appendChild(d);
    return d;
  }

  function open(btn) {
    modal = modal || build();
    if (!modal) { return; }
    trigger = btn;
    document.documentElement.classList.add('av-modal-open');
    if (typeof modal.showModal === 'function') {
      modal.showModal();
    } else {
      modal.setAttribute('open', '');
    }
    modal.querySelector('.av-story-modal__text').scrollTop = 0;
    modal.querySelector('.av-story-modal__close').focus();
    btn.setAttribute('aria-expanded', 'true');
  }

  function close() {
    if (!modal) { return; }
    if (typeof modal.close === 'function' && modal.open) {
      modal.close();
    } else {
      modal.removeAttribute('open');
      cleanup();
    }
  }

  function cleanup() {
    document.documentElement.classList.remove('av-modal-open');
    if (trigger) {
      trigger.setAttribute('aria-expanded', 'false');
      trigger.focus();
    }
  }

  document.addEventListener('click', function (e) {
    var btn = e.target.closest ? e.target.closest('.av-story-toggle, .hn-story') : null;
    if (!btn) { return; }
    e.preventDefault();
    e.stopPropagation();
    open(btn);
  }, true);
})();
