---
title: Pile e prezzi
nav: Pile e prezzi
icon: kartenfaecher
mood: thinking
mood2: happy
card: Bulk, Lotto, Singola: come valuta SortUp, Rarity tap, valute e aggiornamenti dei prezzi.
desc: Come SortUp valuta le carte collezionabili: pile Bulk, Lotto e Singola, soglie delle pile, prezzi da dati pubblici di Cardmarket, Rarity tap, «Guarda meglio», CHF, EUR, USD e aggiornamenti dei prezzi.
lead: Tre pile, una regola: conta il prezzo di mercato. Qui trovi da dove vengono i prezzi, come regolare le soglie e a cosa fare attenzione con le stampe rare.
---

**In breve**

- La pila dipende solo dal prezzo di mercato, non dalla rarità.
- SortUp valuta in modo piuttosto prudente. Il prezzo di vendita esatto di una carta [[g]] conviene ricontrollarlo.
- **GUARDA MEGLIO** significa: un’altra versione della carta potrebbe valere molto di più.
- **Da verificare** significa: la carta va su [[g]], perché quella pila la passi comunque in rassegna carta per carta. Però non conta in nessuna pila.

## Le tre pile

| Pila | Soglia predefinita | Cosa ne fai |
|---|---|---|
| [[r]] | sotto CHF {{red_below}} | Nella scatola del bulk, vendibile solo in un grande lotto |
| [[y]] | da CHF {{red_below}} a {{lot_to}} | Da vendere in un lotto o come playset |
| [[g]] | da CHF {{green_from}} | Da vendere singolarmente o nel raccoglitore |
| [[u]] | scelta aperta o nessun prezzo noto | Mettila su [[g]] e controllala lì a mano. Conteggio a parte, in nessuna pila |

Una Secret Rare costosa finisce su [[g]], perché lo dice il suo prezzo. Una vecchia Secret Rare con un basso valore di rivendita finisce su [[r]] o [[y]], ed è giusto anche così.

## Regolare le soglie

In **Impostazioni › Soglie delle pile** stabilisci da quale valore una carta va su [[r]] e da quale su [[g]]. Tutto quello che sta in mezzo è [[y]]. Se cambi valuta, SortUp converte le soglie.

:::screen settings "Impostazioni: soglie delle pile, valuta e opzioni di scansione"
- .srow.lim | **Bulk sotto** questo valore.
- .srow.lim2 | **Singola da** questo valore.
- .srow.cur | **Valuta:** CHF, EUR o USD.
- .srow.rar | **Chiedi la rarità:** Rarity tap attivo o spento.
- .srow.vib | **Vibrazione per pila.**
- .srow.area | **Area di scansione:** stretta, normale o alta.
:::

:::say tip
I commercianti spesso alzano la soglia [[g]], per esempio a CHF 2.00, perché vendere carte singole conviene solo da lì.
:::

## Da dove vengono i prezzi

SortUp usa solo dati pubblici. Il prezzo è la **media delle vendite degli ultimi 7 giorni** su Cardmarket, per una carta in buone condizioni. Un picco di prezzo passeggero non conta: se la settimana supera di oltre tre volte la media a 30 giorni, vale la media a 30 giorni. Se non ci sono vendite, SortUp prende l’offerta più economica e aggiunge «Prezzo incerto».

Nello scanner compare per esempio **≈ CHF 0.45 · da 0.03**: prima il prezzo usato per lo smistamento, poi l’offerta più economica.

- **Pokémon:** prezzo per stampa. Reverse Holo e stampe solo holo hanno un prezzo proprio.
- **Yu-Gi-Oh!:** i dati pubblici conoscono la carta, non la stampa. Il prezzo Cardmarket della versione più economica vale quindi solo per la stampa più economica. Le stampe più care come Gold, Starlight o Secret Rare SortUp le valuta in base al prezzo USA proprio di quella stampa, convertito e ridotto con prudenza. Per Starlight, Quarter Century, Grand Master ed Extended Art questo prezzo manca spesso. SortUp allora non tira a indovinare e segna la carta come **da verificare**. Se sotto lo stesso codice può esserci anche una di queste versioni, compare una nota, per esempio «Potrebbe essere anche Starlight». Puoi cambiarla nelle info della carta.
- **Senza prezzo:** la carta viene segnata **da verificare** e va su [[g]].

## Rarity tap

Alcuni codici del set esistono in più rarità con prezzi molto diversi. Se i prezzi distano più di CHF {{rarity_diff}}, ti chiedo velocemente quale hai davanti.

:::screen rarity "Rarity tap: più rarità sotto un codice"
- .sheet .sh-t | SortUp chiede solo se la differenza è abbastanza grande.
- .sheet .opt.hot | Tocca la rarità che hai in mano. Conta il suo prezzo.
- .sheet .opt.holo | Le versioni rare si riconoscono da rilievo, lamina e simbolo di rarità.
- c:.sheet .skip | **Continua senza scegliere:** vedi sotto.
:::

Cosa succede senza scelta:

- **Yu-Gi-Oh!:** conta la rarità più economica. Così nessuna carta finisce per sbaglio troppo cara su [[g]]. Con 4 o più rarità sotto un codice (come Rarity Collection), SortUp mostra sempre un avviso.
- **Pokémon:** la carta viene segnata **da verificare**, provvisoriamente con il prezzo più economico, e va su [[g]]. Se poi lo scanner la legge chiaramente, corregge la voce da solo. Altrimenti scegli quella giusta nella sessione.

Vuoi andare più veloce? Disattiva **Chiedi la rarità** e correggi alla fine nella sessione: tocca la voce, scegli la rarità vera.

## «Guarda meglio»

Se un’altra stampa della stessa carta vale molto di più, per esempio un vecchio set, una 1st Edition o un’altra rarità, SortUp segna la carta con **GUARDA MEGLIO** e mostra quanto potrebbe valere. Controlla allora set, edizione, rarità e condizione. La differenza che fa scattare l’avviso la imposti nelle impostazioni (predefinito: CHF {{warn_span}}).

## Casi particolari

- **Carte giapponesi e stampe speciali** vengono valutate se sono nei dati delle carte. Altrimenti «Prezzo mancante» e **da verificare**.
- **Reverse Holo, 1st Edition e varianti simili** la fotocamera non le vede. Conta il prezzo standard. Se la variante valesse [[g]], lo scanner ti avvisa. Nella sessione scegli la variante a mano.
- **La condizione** (Near Mint, Played …) l’app non la vede. I prezzi valgono per carte in buono stato.

## Valuta e cambi

SortUp calcola in **CHF** (predefinito), **EUR** o **USD**, con i tassi della Banca centrale europea. Offline vale l’ultimo tasso noto.

## Dati delle carte e aggiornamenti

| Dati | Fonte |
|---|---|
| Carte Yu-Gi-Oh! e codici del set | YGOPRODeck |
| Carte Pokémon | TCGdex |
| Prezzi | dati pubblici di Cardmarket |
| Tassi di cambio | Banca centrale europea |

In **Impostazioni › Dati delle carte › Aggiorna automaticamente** scegli quando SortUp prende prezzi nuovi: **a ogni avvio** (predefinito), **ogni giorno**, **ogni settimana** o **solo manuale**. Senza internet vale l’ultimo stato.

## Rivalutare

Viene salvato il prezzo **del momento della scansione**. Con **Rivaluta** accanto al valore di mercato della sessione vedi una sessione vecchia ai prezzi di oggi. Le carte che oggi andrebbero in un’altra pila restano dove sono e vengono segnate. Così riordini in modo mirato.
