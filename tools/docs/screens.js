/* SortUp Docs – zusätzliche App-Mockups (ergänzen SCREENS aus dem Kit, gleiche Design-Tokens wie die App).
   Texte auf Deutsch; Übersetzung über I18N + DOCS_I18N (tools/docs/i18n.json). Kartennamen sind erfunden. */
(function () {
  const dot = c => `<span class="ddot" style="background:var(--${c});box-shadow:0 0 .55em var(--${c})"></span>`;
  const tog = on => `<span class="tg${on ? ' on' : ''}"><i></i></span>`;
  const row = (c, name, code, qty, price, extra = '') => `<div class="lrow">${dot(c)}<div class="n"><b>${name}</b><span class="mono">${code}</span>${extra}</div><span class="q">${qty}</span><b class="p">${price}</b></div>`;

  Object.assign(SCREENS, {
    /* Sitzungsliste */
    sessions: () => `${sbar}<div class="scr">
      <div class="ttl"><div><small>Sitzungen</small><h4>Deine Sitzungen</h4></div></div>
      <div class="segs"><span class="on">Alle</span><span>Sortieren</span><span>Pack-Opening</span><span>Ankauf</span></div>
      <div class="ses active"><div class="ic"><i class="su" data-su="box"></i></div><div class="n"><b>Kiste 3</b><small>Sortieren · 268 Karten</small></div><div class="v"><b>CHF 84.20</b><span class="act">AKTIV</span></div></div>
      <div class="ses"><div class="ic"><i class="su" data-su="booster"></i></div><div class="n"><b>Booster-Display #4</b><small>Pack-Opening · 216 Karten</small></div><div class="v"><b>CHF 112.40</b><small>+26 %</small></div></div>
      <div class="ses"><div class="ic"><i class="su" data-su="ankauf"></i></div><div class="n"><b>Sammlung Huber</b><small>Ankauf · 1’400 Karten</small></div><div class="v"><b>CHF 271.60</b><small>Angebot 104.60</small></div></div>
      <div class="newbtn">+ Neue Sitzung</div>
      </div>${tabbar('ses')}`,

    /* Sitzung im Detail */
    session: () => `${sbar}<div class="scr">
      <div class="ttl"><div><small>Sortieren</small><h4>Kiste 3</h4></div><div class="chips"><span class="chip x"><i class="su" data-su="tempo"></i> 38/min</span></div></div>
      <div class="piles3"><div class="r"><small>Bulk</small><b>212</b><span>CHF 18.40</span></div><div class="y"><small>Lot</small><b>47</b><span>CHF 24.10</span></div><div class="g"><small>Einzeln</small><b>9</b><span>CHF 41.70</span></div></div>
      <div class="card goalbar"><div class="gtop"><b>268 / 500</b><span>⏳ noch ~6 min</span></div><div class="xpbar"><i style="width:54%"></i></div><small>Zielmenge</small></div>
      <div class="card list">
        ${row('single', 'Sternenhort-Drache', 'HRT-DE001', '×1', '12.40', '<em class="tag-v">3 Varianten</em>')}
        ${row('single', 'Mondlicht-Wächterin', 'HRT-DE017', '×2', '6.90', '<em class="tag-w">GENAU HINSCHAUEN</em>')}
        ${row('lot', 'Kristall-Golem', 'HRT-DE042', '×3', '0.45')}
        ${row('unknown', 'Nebelfuchs', 'HRT-JP088', '×1', '–', '<em class="tag-g">PREIS FEHLT</em>')}
        ${row('bulk', 'Kiesel-Kobold', 'HRT-DE063', '×14', '0.05')}
      </div>
      <div class="btns2 sm"><span>CSV</span><span class="p">Hier weiterscannen</span></div>
      </div>`,

    /* Scanner mit Rarity-Tap */
    rarity: () => SCREENS.scanner().replace('<div class="loot" data-loot>', '<div class="loot" data-loot style="display:none">') + `
      <div class="sheet"><div class="grab"></div>
        <b class="sh-t">Mehrere Raritäten – welche liegt vor?</b>
        <span class="mono sh-c">HRT-DE001 · Sternenhort-Drache</span>
        <div class="opt"><span class="rr">Common</span><b>CHF 0.12</b></div>
        <div class="opt hot"><span class="rr">Ultra Rare</span><b>CHF 3.40</b></div>
        <div class="opt holo"><span class="rr">Starlight Rare</span><b>CHF 89.00</b></div>
        <div class="skip">Ohne Auswahl weiter (günstigste zählt)</div>
      </div>`,

    /* Einstellungen */
    settings: () => `${sbar}<div class="scr settings">
      <div class="ttl"><div><small>Profil</small><h4>Einstellungen</h4></div></div>
      <div class="grp"><h5>Stapel-Grenzen</h5>
        <div class="srow lim"><span>${dot('bulk')} Rot (Bulk) unter</span><b>CHF 0.30</b></div>
        <div class="srow lim2"><span>${dot('single')} Grün (Einzeln) ab</span><b>CHF 1.00</b></div>
        <div class="srow cur"><span>Währung</span><span class="segm"><i class="on">CHF</i><i>EUR</i><i>USD</i></span></div>
        <div class="srow rar"><span>Rarität abfragen</span>${tog(true)}</div></div>
      <div class="grp"><h5>Scannen</h5>
        <div class="srow vib"><span>Vibration pro Stapel</span>${tog(false)}</div>
        <div class="srow direct"><span>Direkt im Scanner starten</span>${tog(false)}</div>
        <div class="srow area"><span>Scan-Bereich</span><span class="segm"><i>Schmal</i><i class="on">Normal</i><i>Hoch</i></span></div></div>
      <div class="grp"><h5>Spiele</h5>
        <div class="srow"><span>Yu-Gi-Oh!</span>${tog(true)}</div>
        <div class="srow poke"><span>Pokémon inkl. JP</span>${tog(true)}</div></div>
      </div>`,

    /* Suche über alle Sitzungen */
    search: () => `${sbar}<div class="scr">
      <div class="ttl"><div><small>Suche</small><h4>Wo liegt die Karte?</h4></div></div>
      <div class="sfield"><i class="su" data-su="lupe"></i><span class="mono">HRT-DE0</span><i class="caret"></i></div>
      <small class="hits">3 Treffer in 2 Sitzungen · CHF 25.75</small>
      <div class="card list">
        ${row('single', 'Sternenhort-Drache', 'HRT-DE001', '×1', '12.40', '<em class="tag-s">aus «Kiste 3»</em>')}
        ${row('single', 'Mondlicht-Wächterin', 'HRT-DE017', '×2', '6.90', '<em class="tag-s">aus «Binder alt»</em>')}
        ${row('lot', 'Kristall-Golem', 'HRT-DE042', '×3', '0.45', '<em class="tag-s">aus «Kiste 3»</em>')}
      </div>
      </div>${tabbar('')}`,

    /* Onboarding: Wofür nutzt du die App? */
    onboarding: () => `${sbar}<div class="scr onb">
      <div class="onb-h"><span data-hortli="happy" data-nocard></span><div class="sbub">Freut mich, Alex! Was hast du mit deinem Hort vor?</div></div>
      <div class="pers on"><i class="su" data-su="besen"></i><div><b>Sammlung aufräumen</b><small>Endlich wissen, was in den Kisten steckt.</small></div></div>
      <div class="pers"><i class="su" data-su="muenze"></i><div><b>Karten verkaufen</b><small>Die wertvollen Karten rausfischen und listen.</small></div></div>
      <div class="pers"><i class="su" data-su="ankauf"></i><div><b>Ankauf für meinen Shop</b><small>Sammlungen in Minuten bewerten und Angebote machen.</small></div></div>
      <div class="pers"><i class="su" data-su="booster"></i><div><b>Packs öffnen</b><small>Booster, Displays, Tins – und sehen, was sie wirklich bringen.</small></div></div>
      <div class="scanbtn" style="margin-top:auto">Weiter</div>
      </div>`,

    /* Stufen in der App */
    plans: () => `${sbar}<div class="scr">
      <div class="ttl"><div><small>Upgrade</small><h4>Mehr aus deinem Hort</h4></div><span data-hortli="excited" data-crown data-nocard class="pl-h"></span></div>
      <div class="segs per"><span>Woche</span><span class="on">Monat</span><span>Jahr</span></div>
      <div class="plan pro"><div class="pt"><b>Pro</b><span class="pop">BELIEBT</span></div><small>Unbegrenzt scannen · unbegrenzt Sitzungen · Verlauf · Text- &amp; CSV-Export · Datensicherung</small></div>
      <div class="plan biz2"><div class="pt"><b>Business</b></div><small>Alles aus Pro · Ankaufs-Modus mit Angebot pro Sammlung · Prioritäts-Support</small></div>
      <div class="plan free"><div class="pt"><b>Gratis</b><span class="act">AKTIV</span></div><small>100 Scans pro 7 Tage · 2 Sitzungen · alle Sortier-Grundfunktionen</small></div>
      <div class="scanbtn">Pro freischalten</div>
      <div class="restore">Käufe wiederherstellen · Code einlösen</div>
      </div>`
  });
})();
