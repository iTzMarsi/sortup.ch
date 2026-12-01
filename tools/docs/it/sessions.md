---
title: Sessioni ed export
nav: Sessioni ed export
icon: ordner
mood: happy
mood2: wink
card: Ogni scatola la sua sessione. Cronologia, quantità obiettivo, ricerca ed export CSV.
desc: Le sessioni in SortUp: tenere separate scatole, aperture di buste e acquisti, quantità obiettivo con stima, carte al minuto, modificare, spostare e cercare voci, export CSV.
lead: Ogni scatola, ogni busta, ogni acquisto ha la sua sessione con contatori, valore e cronologia. Così tutto resta ben separato.
---

## Cos’è una sessione?

Una sessione è una cartella per un giro di scansioni: «Scatola 3», «Vecchio raccoglitore» o «Display di booster #4». Ogni scansione finisce nella **sessione attiva**. Ce ne sono tre tipi:

| Tipo | Per | In più |
|---|---|---|
| **Smistamento** | Scatole, raccoglitori, collezioni | Contatori e valore per pila |
| **Apertura buste** | Booster, display, tin | Pagato, guadagno, media per busta ([di più](../packs/)) |
| **Acquisto** | Valutare e acquistare collezioni | Un’offerta in pochi secondi ([di più](../buying/)) [[biz]] |

:::screen sessions "Elenco delle sessioni con filtro per tipo"
- .segs | Filtra per tipo: tutte, smistamento, apertura buste o acquisto.
- .ses.active | La **sessione attiva**. È qui che lo scanner sta contando.
- l:.ses:nth-of-type(4) .v | Le aperture di buste mostrano il guadagno, gli acquisti l’offerta.
- c:.newbtn | Crea una **nuova sessione**: nome, tipo e, se vuoi, una quantità obiettivo.
:::

## Creare una nuova sessione

1. In basso tocca **Sessioni**, poi **Nuova sessione**.
2. Inserisci un nome, ad esempio «Scatola 3».
3. Scegli il tipo: smistamento, apertura buste o acquisto.
4. Se vuoi, imposta una **quantità obiettivo**, ad esempio il numero stimato di carte nella scatola.

La nuova sessione diventa subito attiva. Per tornare a una più vecchia, aprila e tocca **Continua a scansionare qui**.

:::say info "Gratis: 2 sessioni"
Con il piano gratuito hai **2 sessioni** contemporaneamente, ad esempio una scatola e un’apertura buste. Sessioni illimitate con cronologia sono incluse da Pro in su. Vedi [Piani e abbonamenti](../plans/).
:::

## La sessione nel dettaglio

:::screen session "Una sessione con quantità obiettivo e voci"
- .piles3 | Numero e valore per pila.
- c:.ttl .chips | **Carte al minuto**, la mediana delle ultime 20 scansioni. Le pause oltre 10 minuti non contano.
- .goalbar | **Quantità obiettivo** con la stima di quanto manca.
- .tag-v | **Varianti:** con questo codice esistono più rarità. Tocca e scegli quella vera.
- .tag-w | **Guarda meglio:** un’altra stampa vale molto di più.
- .tag-g | **Prezzo mancante:** grigia nel bulk, controlla a mano.
- .btns2 .p | **Continua a scansionare qui** rende attiva questa sessione e apre lo scanner.
:::

## Modificare le voci

Le carte uguali sono raggruppate in una riga, con la quantità (×3). Come funziona:

- **Tocca:** quantità e dettagli. Qui scegli anche la rarità o la variante. Quantità 0 elimina la riga.
- **Pressione lunga:** avvia la selezione. Poi elimina più carte insieme o **spostale in un’altra sessione**.
- **Scorri due volte a sinistra:** elimina la voce.

Puoi ordinare per **Prima le più recenti**, **Prima le più care**, **Prima le più economiche** o **Nome A–Z**.

:::say tip
Hai scansionato per sbaglio nella sessione sbagliata? Pressione lunga sulla prima carta, tocca le altre, scegli **Sposta in …**. Fatto.
:::

## Cercare in tutte le sessioni

«Dov’era quel drago?» La **Ricerca** nella barra in basso cerca in tutte le tue sessioni per nome o codice del set. Vedi in quale sessione si trova la carta e quanto vale.

:::screen search "Ricerca in tutte le sessioni"
- .sfield | Digita un nome o un codice del set, almeno due caratteri.
- c:.hits | Risultati, numero di sessioni e valore totale.
- .tag-s | In quale sessione si trova la carta.
:::

Vengono mostrati i primi 200 risultati, prima i più cari. Cerca in modo più preciso se ne vuoi meno.

## Esportazione per Excel e Google Sheets

[[pro]] Ogni sessione offre due modi per passare i dati:

- **Esporta CSV:** un file per Excel o Google Sheets (separato da punto e virgola, UTF-8). Colonne tra cui: codice del set, nome, rarità, pila, quantità, prezzo, totale e se la carta è stata scansionata o inserita a mano.
- **Condividi il riepilogo:** un breve testo con numero e valore per pila, ad esempio per WhatsApp o e-mail.

:::say pro
L’export è ideale per mettere in vendita le carte verdi su Cardmarket, Ricardo o nel tuo negozio. In Excel basta filtrare la colonna «Pila».
:::
