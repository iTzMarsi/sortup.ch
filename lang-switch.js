/* SortUp – Sprach-Umschalter (Startseite, Rechtstexte, Einlöse-Seite)
   Markup: .lsw > button.lsw-btn + .lsw-menu > a[data-lang]
   - Klick auf den ganzen Knopf öffnet das Menü, Klick ausserhalb / Esc schliesst es.
   - Pfeiltasten, Home/End und Tab funktionieren wie in einem Menü.
   - Die Wahl wird als «sortup.lang» gespeichert. Seiten, die selbst umschalten wollen,
     hören auf das Ereignis «lsw:pick» und rufen preventDefault() auf; sonst folgt der Link
     (Rechtstexte behalten dabei den Abschnitt in der Adresse, die Anker sind in allen Sprachen gleich). */
(function () {
  'use strict';
  function setup(root) {
    if (root.dataset.lswReady) return;
    root.dataset.lswReady = '1';
    var btn = root.querySelector('.lsw-btn');
    var menu = root.querySelector('.lsw-menu');
    var items = Array.prototype.slice.call(menu.querySelectorAll('a[data-lang]'));
    if (!btn || !menu || !items.length) return;

    function isOpen() { return root.classList.contains('open'); }
    function current() {
      for (var i = 0; i < items.length; i++) if (items[i].getAttribute('aria-current') === 'true') return i;
      return 0;
    }
    function open(focusIdx) {
      root.classList.add('open');
      btn.setAttribute('aria-expanded', 'true');
      if (focusIdx != null) items[(focusIdx + items.length) % items.length].focus();
    }
    function close(returnFocus) {
      if (!isOpen()) return;
      root.classList.remove('open');
      btn.setAttribute('aria-expanded', 'false');
      if (returnFocus) btn.focus();
    }

    btn.addEventListener('click', function () { isOpen() ? close(false) : open(null); });
    btn.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); open(current()); }
      else if (e.key === 'Escape') close(true);
    });
    menu.addEventListener('keydown', function (e) {
      var i = items.indexOf(document.activeElement);
      if (e.key === 'ArrowDown') { e.preventDefault(); items[(i + 1) % items.length].focus(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); items[(i - 1 + items.length) % items.length].focus(); }
      else if (e.key === 'Home') { e.preventDefault(); items[0].focus(); }
      else if (e.key === 'End') { e.preventDefault(); items[items.length - 1].focus(); }
      else if (e.key === 'Escape') { e.preventDefault(); close(true); }
      else if (e.key === 'Tab') close(false);
    });
    document.addEventListener('pointerdown', function (e) { if (!root.contains(e.target)) close(false); });

    items.forEach(function (a) {
      a.addEventListener('click', function (e) {
        var lang = a.getAttribute('data-lang');
        try { localStorage.setItem('sortup.lang', lang); } catch (_) {}
        var ev;
        try { ev = new CustomEvent('lsw:pick', { detail: { lang: lang }, cancelable: true }); }
        catch (_) { ev = document.createEvent('CustomEvent'); ev.initCustomEvent('lsw:pick', false, true, { lang: lang }); }
        if (!root.dispatchEvent(ev)) {
          e.preventDefault();
          items.forEach(function (x) { x.setAttribute('aria-current', x === a ? 'true' : 'false'); });
          var cur = root.querySelector('.lsw-cur'); if (cur) cur.textContent = lang.toUpperCase();
          close(true);
          return;
        }
        if (a.hasAttribute('data-keep-hash') && location.hash) {
          e.preventDefault();
          location.href = a.getAttribute('href').split('#')[0] + location.hash;
        }
      });
    });
  }
  function init() { Array.prototype.forEach.call(document.querySelectorAll('.lsw'), setup); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
