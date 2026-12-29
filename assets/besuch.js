/* SortUp – Besuchszähler und markierte Store-Links (Startseite, Anleitung; auf /redeem/ nur die Links)

   Zählt Besuche sowie Klicks auf App Store und Google Play, mit Quelle. Keine Cookies, nichts wird auf dem
   Gerät gespeichert, niemand wird wiedererkannt. Es gehen nur diese Angaben raus: Ereignis, Quelle, Kampagne.
   Gezählt wird auf unserem Server in Zürich (Function «besuch» im App-Repo, functions/src/web/).
   Mehr erfassen? Zuerst die Datenschutzerklärung anpassen («Website sortup.ch»).

   Quelle: ?utm_source=flyer (&utm_campaign=messe-januar) in der Adresse, sonst die Seite, von der jemand kommt. */
(function () {
  'use strict';
  var API = 'https://europe-west6-sortup.cloudfunctions.net/besuch';
  var APPLE_PT = '129882990'; // Provider-Token aus App Store Connect › Analyse › Kampagnen, auch in tools/build_site.py
  var BEKANNT = [[/(^|\.)instagram\.com$/, 'instagram'], [/(^|\.)tiktok\.com$/, 'tiktok'], [/(^|\.)(youtube\.com|youtu\.be)$/, 'youtube'],
    [/(^|\.)(facebook\.com|fb\.me)$/, 'facebook'], [/(^|\.)(whatsapp\.com|wa\.me)$/, 'whatsapp'], [/(^|\.)(discord\.com|discord\.gg)$/, 'discord'],
    [/(^|\.)reddit\.com$/, 'reddit'], [/(^|\.)(twitter\.com|x\.com|t\.co)$/, 'x'], [/(^|\.)google\.[a-z.]+$/, 'google'],
    [/(^|\.)bing\.com$/, 'bing'], [/(^|\.)duckduckgo\.com$/, 'duckduckgo'], [/(^|\.)ecosia\.org$/, 'ecosia']];
  var nurLinks = document.documentElement.hasAttribute('data-nicht-zaehlen');

  function sauber(s) { return (s || '').toLowerCase().replace(/[^a-z0-9_-]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 30); }
  function param(n) { try { return sauber(new URLSearchParams(location.search).get(n)); } catch (_) { return ''; } }
  function herkunft() { try { return document.referrer ? new URL(document.referrer).hostname : ''; } catch (_) { return ''; } }

  var von = herkunft();
  var intern = von === location.hostname;
  var quelle = param('utm_source');
  var kampagne = param('utm_campaign');
  if (!quelle && nurLinks) quelle = 'code'; // Einlöse-Seite: kommt über einen Creator- oder Geschenkcode
  if (!quelle && von && !intern) {
    quelle = 'andere';
    for (var i = 0; i < BEKANNT.length; i++) if (BEKANNT[i][0].test(von)) { quelle = BEKANNT[i][1]; break; }
  }

  /* Wer «Nicht verfolgen» eingeschaltet hat, wird nicht gezählt. Automatisierte Browser auch nicht. */
  var aus = nurLinks || navigator.webdriver || navigator.doNotTrack === '1' || navigator.globalPrivacyControl === true;
  function melden(ereignis) {
    if (aus) return;
    var text = JSON.stringify({ e: ereignis, q: quelle || 'direkt', k: kampagne });
    try {
      if (navigator.sendBeacon && navigator.sendBeacon(API, text)) return;
      fetch(API, { method: 'POST', body: text, keepalive: true, mode: 'no-cors', credentials: 'omit' }).catch(function () {});
    } catch (_) {}
  }

  /* Ein Besuch = jemand kommt von aussen. Weiterklicken, Neuladen und Zurück zählen nicht nochmals. */
  var nav = (performance.getEntriesByType && performance.getEntriesByType('navigation')[0]) || {};
  if (!intern && nav.type !== 'reload' && nav.type !== 'back_forward') melden('besuch');

  function store(url) {
    return url.hostname === 'play.google.com' ? 'android' : url.hostname === 'apps.apple.com' ? 'ios' : '';
  }
  /* Quelle an den Link hängen, kurz bevor er geöffnet wird: an die Stores und beim Weiterklicken auf der Seite. */
  function markieren(a) {
    var url;
    try { url = new URL(a.href); } catch (_) { return ''; }
    var s = store(url);
    if (s === 'android') {
      url.searchParams.set('referrer', 'utm_source=' + (quelle || 'website') + '&utm_medium=website' + (kampagne ? '&utm_campaign=' + kampagne : ''));
      a.href = url.href;
    } else if (s === 'ios' && APPLE_PT && url.pathname !== '/redeem') {
      url.searchParams.set('pt', APPLE_PT);
      url.searchParams.set('ct', ('web' + (quelle ? '-' + quelle : '') + (kampagne ? '-' + kampagne : '')).slice(0, 30));
      url.searchParams.set('mt', '8');
      a.href = url.href;
    } else if (!s && quelle && url.origin === location.origin && url.pathname !== location.pathname) {
      url.searchParams.set('utm_source', quelle);
      if (kampagne) url.searchParams.set('utm_campaign', kampagne);
      a.href = url.href;
    }
    return s;
  }
  function link(e) { return e.target && e.target.closest ? e.target.closest('a[href]') : null; }
  document.addEventListener('pointerdown', function (e) { var a = link(e); if (a) markieren(a); }, true);
  function klick(e) {
    if (e.type === 'auxclick' && e.button !== 1) return;
    var a = link(e), s = a ? markieren(a) : '';
    if (s) melden(s);
  }
  document.addEventListener('click', klick, true);
  document.addEventListener('auxclick', klick, true);
})();
