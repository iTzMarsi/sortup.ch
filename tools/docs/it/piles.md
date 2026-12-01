---
title: Pile e prezzi
nav: Pile e prezzi
icon: kartenfaecher
mood: thinking
mood2: happy
card: Bulk, Lotto, Singola – come valuta SortUp, rarity tap, valute e aggiornamenti dei prezzi.
desc: Come SortUp valuta le carte collezionabili: le pile Bulk, Lotto e Singola, le soglie, la formula di prezzo dai dati Cardmarket, il rarity tap, «guarda meglio», CHF/EUR/USD e gli aggiornamenti dei prezzi.
lead: Tre pile, una regola: conta solo il prezzo di mercato. Ti spiego da dove vengono i prezzi, come regolare le soglie e a cosa fare attenzione con le stampe rare.
---

## Le tre pile

| Pila | Colore | Soglia predefinita | Cosa ne fai |
|---|---|---|---|
| [[r]] | Rosso | sotto CHF 0.30 | Nella scatola del bulk, vendibile solo in un grande lotto |
| [[y]] | Giallo | da CHF 0.30 a 0.99 | Vendere in lotto o come playset |
| [[g]] | Verde | da CHF 1.00 | Vendere singolarmente o nel raccoglitore |
| [[u]] | Grigio | nessun prezzo noto | Finisce nel bulk, ma segnata: controlla a mano |

La pila dipende **solo dal prezzo di mercato**, non dalla rarità. Una Secret Rare costosa finisce automaticamente in [[g]], perché lo dice il suo prezzo. Una vecchia Secret Rare con un basso valore di rivendita finisce in [[r]] o [[y]], ed è giusto così.

## Regolare le soglie

In **Impostazioni › Soglie delle pile** decidi da quando una carta è rossa e da quando è verde. Tutto ciò che sta in mezzo è giallo.

:::screen settings "Impostazioni: soglie delle pile, valuta e opzioni di scansione"
- .srow.lim | **Rosso (bulk) sotto** questo valore. Predefinito CHF 0.30.
- .srow.lim2 | **Verde (singola) da** questo valore. Predefinito CHF 1.00.
- .srow.cur | **Valuta:** CHF, EUR o USD. Al cambio, SortUp converte le soglie.
- .srow.rar | **Chiedi la rarità:** attiva o disattiva il rarity tap.
- .srow.vib | **Vibrazione per pila:** 1×, 2× o 3×.
- .srow.area | **Area di scansione:** stretta, normale o alta.
:::

:::say tip
I negozianti spesso alzano la soglia verde, ad esempio a CHF 2.00, perché vendere singolarmente conviene solo da lì. Per la tua collezione il valore predefinito di solito va bene.
:::

## Da dove vengono i prezzi

SortUp valuta **in modo piuttosto prudente**. Per la domanda «Bulk, Lotto o Singola?» basta e avanza. Il prezzo di vendita esatto di una carta verde conviene ricontrollarlo.

- **Pokémon:** listino prezzi pubblico di Cardmarket, per stampa. Prezzo = (media delle vendite degli ultimi 7 giorni + offerta più economica) ÷ 2.
- **Yu-Gi-Oh!:** la stessa formula dal listino Cardmarket, per la versione più economica della carta. Le rarità superiori con lo stesso codice del set ricevono il prezzo della loro rarità dai dati di YGOPRODeck, se è più alto.
- **Senza prezzo:** se l’app non trova un prezzo, la carta finisce nel bulk, segnata in grigio.

La fonte esatta è indicata nell’app in **Impostazioni › Come funziona la valutazione?**.

## Rarity tap

Alcuni codici del set esistono in più rarità con prezzi molto diversi, ad esempio Common, Ultra Rare e Starlight Rare. In quel caso ti chiedo brevemente quale hai davanti.

:::screen rarity "Rarity tap: più rarità con lo stesso codice"
- .sheet .sh-t | SortUp chiede solo se i prezzi sono **distanti più di CHF 2.00**.
- .sheet .opt.hot | Tocca la rarità che hai in mano. Conta il suo prezzo.
- .sheet .opt.holo | Le versioni rare si riconoscono da rilievo, effetto olografico e simbolo di rarità.
- c:.sheet .skip | **Continua senza scegliere:** conta la più economica. Puoi correggere più tardi nella sessione.
:::

Per i **Pokémon**, continuare senza scegliere non conta più in silenzio la più economica: la carta viene segnata **da verificare** così puoi guardarla nella sessione. Altro in [Scansione](../scanner/#pokemon-beta).

Senza rarity tap conta sempre la rarità **più economica**. Così le carte rare non finiscono mai per errore in [[g]]. Se vuoi essere più veloce e preferisci controllare le carte rare alla fine, disattiva **Chiedi la rarità** e correggi nella sessione: tocca la voce, scegli la rarità vera.

## «Guarda meglio»

A volte un’altra stampa della stessa carta vale molto di più del prezzo assegnato: un vecchio set, una 1st Edition o un’altra rarità. SortUp segna allora la carta con **GUARDA MEGLIO** e mostra fino a quanto valgono le altre stampe. Controlla set, edizione, rarità e condizione.

Da quale differenza di prezzo scatta l’avviso lo imposti nelle impostazioni (predefinito: CHF 10.00).

## Casi particolari

- **Carte giapponesi e stampe speciali** vengono valutate correttamente se sono nella banca dati. Altrimenti grigie, «prezzo mancante».
- **Pokémon reverse holo** non vengono riconosciuti separatamente. L’app mostra il prezzo standard, mentre le versioni reverse holo hanno spesso un altro valore. Controllale a mano.
- **La condizione** (near mint, giocata …) l’app non la vede. I prezzi valgono per carte in buono stato.

## Valuta e cambi

SortUp calcola in **CHF** (predefinito), **EUR** o **USD**. I cambi vengono dalla Banca centrale europea e si aggiornano circa ogni 6 ore. Offline vale l’ultimo cambio noto.

## Dati delle carte e aggiornamenti

| Dati | Dimensione | Fonte |
|---|---|---|
| Carte Yu-Gi-Oh!, codici del set e prezzi | circa 20 MB | YGOPRODeck, listino Cardmarket |
| Catalogo Pokémon | incluso nell’app | TCGdex |
| Prezzi Pokémon | scaricati | Listino Cardmarket |
| Cambi | piccoli | Banca centrale europea |

Ogni quanto l’app controlla lo imposti in **Impostazioni › Dati delle carte › Aggiorna automaticamente**:

- **A ogni avvio** (predefinito): all’apertura SortUp controlla, al massimo ogni 30 minuti, se ci sono prezzi nuovi, e scarica solo in quel caso.
- **Ogni giorno** o **Ogni settimana:** nuovo download quando i dati hanno più di 24 ore o 7 giorni.
- **Solo manuale:** solo quando tocchi tu **Aggiorna**.

Senza internet vale semplicemente l’ultimo stato, e l’app recupera alla prossima apertura con connessione.

## Rivalutare

Il prezzo salvato è quello **del momento della scansione**. Per vedere una sessione più vecchia con i prezzi di oggi, tocca **Rivaluta (prezzi di oggi)** nella sessione. Le carte che oggi andrebbero in un’altra pila restano dove sono e vengono segnate, così puoi rismistarle in modo mirato.
