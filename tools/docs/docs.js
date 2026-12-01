/* SortUp Docs – Laufzeit: Mockups rendern und übersetzen, Hortli zeigt auf Bildschirm-Elemente,
   Suche, Inhaltsverzeichnis, Lesefortschritt. Braucht /assets/kit.js (SCREENS, hortliSVG, mountSu, I18N). */
(function () {
  'use strict';
  const LANG = document.documentElement.dataset.lang || 'de';
  const LI = { en: 0, fr: 1, it: 2 }[LANG];
  const DICT = Object.assign({}, typeof I18N === 'object' ? I18N : {}, window.DOCS_I18N || {});
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const UI = window.DOCS_UI || {};

  /* ---------- Übersetzung der Mockups (gleiches Verfahren wie auf der Startseite) ---------- */
  function trNode(root) {
    if (LANG === 'de' || !root) return;
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: n => n.parentElement && !n.parentElement.closest('script,style,svg,.mono') ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT,
    });
    const nodes = []; while (w.nextNode()) nodes.push(w.currentNode);
    for (const n of nodes) {
      const raw = n.nodeValue, k = raw.replace(/\s+/g, ' ').trim();
      let v = k && DICT[k];
      if (!v && k) { // «aus «Kiste 3»», «3 Varianten» usw.: Zahl/Name als Platzhalter
        const m = k.match(/^(.*?)(\d[\d’'.,]*)(.*)$/);
        if (m && DICT[m[1] + '{0}' + m[3]]) v = DICT[m[1] + '{0}' + m[3]].map(x => x.replace('{0}', m[2]));
      }
      if (!v) continue;
      n.nodeValue = (/^\s/.test(raw) ? ' ' : '') + v[LI] + (/\s$/.test(raw) ? ' ' : '');
    }
  }

  /* ---------- Hortli überall einsetzen ---------- */
  function mountAllHortli(root = document) {
    root.querySelectorAll('[data-hortli]').forEach(el => { if (!el.firstElementChild) mountHortli(el); });
  }
  const LINES = UI.pokes || [];
  function poke(el) {
    if (typeof jump === 'function') jump(el);
    if (!LINES.length) return;
    const t = document.createElement('div');
    t.className = 'poke';
    t.textContent = LINES[Math.floor(Math.random() * LINES.length)];
    document.body.appendChild(t);
    const r = el.getBoundingClientRect();
    t.style.cssText = `position:fixed;left:${Math.min(innerWidth - 260, r.left + r.width * .6)}px;top:${Math.max(70, r.top - 10)}px;z-index:80;max-width:240px;background:var(--surface2);border:1px solid var(--primary);border-radius:14px;padding:8px 12px;font-weight:800;font-size:14px;box-shadow:0 12px 30px -10px rgba(0,0,0,.7);opacity:0;transform:translateY(6px);transition:opacity .25s,transform .25s`;
    requestAnimationFrame(() => { t.style.opacity = 1; t.style.transform = 'none'; });
    setTimeout(() => { t.style.opacity = 0; setTimeout(() => t.remove(), 300); }, 2600);
  }

  /* ---------- Annotierte Screens ---------- */
  function setupShot(fig) {
    const stage = fig.querySelector('.stage');
    const screen = fig.querySelector('.screen');
    const pointer = fig.querySelector('.pointer');
    const items = [...fig.querySelectorAll('.legend li')];
    const ring = document.createElement('div'); ring.className = 'ring-hi'; screen.appendChild(ring);
    const marks = items.map((li, i) => {
      const m = document.createElement('button'); m.type = 'button'; m.className = 'mk'; m.textContent = i + 1;
      m.setAttribute('aria-label', (UI.point || 'Punkt') + ' ' + (i + 1));
      m.addEventListener('click', () => { stopAuto(); activate(i); });
      stage.appendChild(m); return m;
    });
    function geo(i) {
      const sel = items[i].dataset.target;
      const t = sel && screen.querySelector(sel);
      const sr = stage.getBoundingClientRect(), sc = screen.getBoundingClientRect();
      if (!t) return null;
      const r = t.getBoundingClientRect();
      return { x: r.left - sr.left, y: r.top - sr.top, w: r.width, h: r.height, sx: r.left - sc.left, sy: r.top - sc.top };
    }
    function place() {
      items.forEach((li, i) => {
        const g = geo(i); if (!g) { marks[i].style.display = 'none'; return; }
        const ax = li.dataset.at || 'r';
        marks[i].style.left = (ax === 'l' ? g.x : ax === 'c' ? g.x + g.w / 2 : g.x + g.w) + 'px';
        // auf die obere Ecke bzw. Kante setzen, damit der Punkt möglichst wenig Text verdeckt
        marks[i].style.top = Math.max(12, g.y) + 'px';
      });
      if (cur >= 0) activate(cur, true);
    }
    let cur = -1;
    function activate(i, quiet) {
      cur = i;
      items.forEach((li, k) => li.classList.toggle('on', k === i));
      marks.forEach((m, k) => m.classList.toggle('on', k === i));
      const g = geo(i); if (!g) return;
      const pad = 5;
      Object.assign(ring.style, { left: g.sx - pad + 'px', top: g.sy - pad + 'px', width: g.w + pad * 2 + 'px', height: g.h + pad * 2 + 'px' });
      ring.classList.add('on');
      // Hortli fährt auf Höhe des Elements; die Pfote (rechts oben im 200er-Raster bei ~0.99/0.5) zeigt darauf
      const pw = pointer.offsetWidth, ty = g.y + Math.min(g.h / 2, 22);
      const top = Math.max(-10, Math.min(stage.offsetHeight - pw, ty - pw * .5));
      pointer.style.top = top + 'px';
      if (!quiet) {
        const h = pointer.querySelector('.hl');
        if (h && !reduce) { h.classList.remove('jump'); void h.getBoundingClientRect(); h.classList.add('jump'); }
      }
    }
    // Klick bzw. Tipp direkt auf einen markierten Bereich im Screen wählt den passenden Punkt.
    // Bei verschachtelten Bereichen gewinnt der kleinste, der den Klick enthält.
    const phone = fig.querySelector('.phone');
    function hit(x, y) {
      let best = -1, area = Infinity;
      items.forEach((li, i) => {
        const t = li.dataset.target && screen.querySelector(li.dataset.target);
        if (!t) return;
        const r = t.getBoundingClientRect();
        if (x >= r.left - 4 && x <= r.right + 4 && y >= r.top - 4 && y <= r.bottom + 4 && r.width * r.height < area) { area = r.width * r.height; best = i; }
      });
      return best;
    }
    phone.addEventListener('click', e => { const i = hit(e.clientX, e.clientY); if (i >= 0) { stopAuto(); activate(i); } });
    phone.addEventListener('mousemove', e => { phone.style.cursor = hit(e.clientX, e.clientY) >= 0 ? 'pointer' : ''; });
    items.forEach((li, i) => {
      li.tabIndex = 0;
      li.addEventListener('mouseenter', () => { stopAuto(); activate(i); });
      li.addEventListener('focus', () => { stopAuto(); activate(i); });
      li.addEventListener('click', () => { stopAuto(); activate(i); });
    });
    let timer = null, visible = false;
    function startAuto() { if (reduce || timer || items.length < 2) return; timer = setInterval(() => visible && activate((cur + 1) % items.length), 3600); }
    function stopAuto() { clearInterval(timer); timer = null; fig.dataset.manual = '1'; }
    new IntersectionObserver(es => es.forEach(e => {
      visible = e.isIntersecting;
      if (visible && !fig.dataset.manual) startAuto();
    }), { threshold: .4 }).observe(fig);
    new ResizeObserver(place).observe(stage);
    document.fonts && document.fonts.ready.then(place);
    place(); activate(0, true);
  }

  /* ---------- Suche ---------- */
  function setupSearch() {
    const inp = document.getElementById('q'), box = document.getElementById('results');
    if (!inp) return;
    let idx = null;
    const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
    async function load() { if (!idx) idx = await (await fetch(inp.dataset.index)).json(); return idx; }
    inp.addEventListener('focus', load, { once: true });
    inp.addEventListener('input', async () => {
      const q = norm(inp.value.trim());
      if (q.length < 2) { box.classList.remove('on'); return; }
      const words = q.split(/\s+/);
      const hits = (await load()).map(e => {
        const hay = norm(e.t + ' ' + e.h + ' ' + e.x);
        if (!words.every(w => hay.includes(w))) return null;
        const score = words.reduce((s, w) => s + (norm(e.h).includes(w) ? 3 : 0) + (norm(e.t).includes(w) ? 2 : 0) + 1, 0);
        return { e, score };
      }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 8);
      const hl = s => { let o = esc(s); for (const w of words) o = o.replace(new RegExp('(' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<mark>$1</mark>'); return o; };
      box.innerHTML = hits.length
        ? hits.map(({ e }) => {
          const p = norm(e.x).indexOf(words[0]);
          const snip = e.x.slice(Math.max(0, p - 40), p + 90);
          return `<a href="${e.u}"><b>${hl(e.h || e.t)}</b><small>${esc(e.t)} · ${hl(snip)}…</small></a>`;
        }).join('')
        : `<div class="none"><span data-hortli="thinking" data-nocard></span>${esc(UI.nohit || '–')}</div>`;
      mountAllHortli(box);
      box.classList.add('on');
    });
    inp.addEventListener('keydown', e => {
      if (e.key === 'Escape') { inp.value = ''; box.classList.remove('on'); }
      if (e.key === 'Enter') { const a = box.querySelector('a'); if (a) location.href = a.href; }
    });
    document.addEventListener('pointerdown', e => { if (!e.target.closest('.search')) box.classList.remove('on'); });
    document.addEventListener('keydown', e => {
      if (e.key === '/' && document.activeElement !== inp && !/input|textarea/i.test(document.activeElement.tagName)) { e.preventDefault(); inp.focus(); }
    });
  }

  /* ---------- Inhaltsverzeichnis + Fortschritt ----------
     Aktiv ist der Abschnitt, der gerade am meisten Bildschirm einnimmt (nicht der zuletzt überschrittene).
     Der kleine Hortli rechts wechselt seine Stimmung passend zum Abschnitt (data-mood). */
  function setupToc() {
    const links = [...document.querySelectorAll('.toc a')];
    const bar = document.querySelector('.progress');
    const heads = links.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))));
    const mini = document.querySelector('.toc .mini [data-hortli]');
    const article = document.querySelector('article');
    let cur = -1;
    function setMood(m) {
      if (!mini || !m || mini.dataset.hortli === m) return;
      mini.dataset.hortli = m;
      mini.innerHTML = '';
      mountHortli(mini);
      if (!reduce && typeof jump === 'function') jump(mini);
    }
    function onScroll() {
      const h = document.documentElement;
      if (bar) bar.style.width = Math.min(100, h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight) * 100) + '%';
      if (!heads.length || heads.some(x => !x)) return;
      const top = 64, bottom = innerHeight;
      const end = article ? article.getBoundingClientRect().bottom : h.scrollHeight;
      let best = 0, bestVis = -1;
      heads.forEach((el, i) => {
        const a = el.getBoundingClientRect().top;
        const b = i + 1 < heads.length ? heads[i + 1].getBoundingClientRect().top : end;
        const vis = Math.max(0, Math.min(b, bottom) - Math.max(a, top));
        if (vis > bestVis + 1) { bestVis = vis; best = i; }
      });
      // Ganz oben: noch vor dem ersten Abschnitt → erster aktiv; ganz unten: letzter aktiv
      if (h.scrollTop + h.clientHeight >= h.scrollHeight - 4) best = heads.length - 1;
      if (best === cur) return;
      cur = best;
      links.forEach((a, i) => a.classList.toggle('on', i === best));
      setMood(links[best].dataset.mood);
    }
    addEventListener('scroll', onScroll, { passive: true });
    addEventListener('resize', onScroll);
    onScroll();
  }

  /* ---------- Start ---------- */
  document.querySelectorAll('[data-screen]').forEach(el => { el.innerHTML = SCREENS[el.dataset.screen](); });
  mountSu();
  mountAllHortli();
  document.querySelectorAll('.phone').forEach(trNode);
  document.querySelectorAll('.ahead .hl, .say > .hl, .poke-me').forEach(el => el.addEventListener('click', () => poke(el.closest('[data-hortli]') || el)));
  document.querySelectorAll('figure.shot').forEach(setupShot);
  setupSearch();
  setupToc();
  const mb = document.querySelector('.menu-btn');
  if (mb) mb.addEventListener('click', () => { const o = document.body.classList.toggle('nav-open'); mb.setAttribute('aria-expanded', o); });
  document.querySelectorAll('.side a').forEach(a => a.addEventListener('click', () => document.body.classList.remove('nav-open')));
})();
