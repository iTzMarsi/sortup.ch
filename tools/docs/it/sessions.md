---
title: Sessioni ed export
nav: Sessioni ed export
icon: ordner
mood: happy
mood2: wink
card: Ogni scatola la sua sessione. Quantità obiettivo, ricerca ed export CSV.
desc: Le sessioni in SortUp: registrare separatamente scatole, aperture di buste e acquisti, quantità obiettivo con previsione, modificare le voci, spostare, cercare ed esportare in CSV per Excel o Google Sheets.
lead: Ogni scatola, ogni busta e ogni acquisto ha la sua sessione con contatore e valore. Così tutto resta ben separato.
---

**In breve**

- Una sessione è una cartella per un giro di scansioni. Scansioni sempre nella **sessione attiva**.
- Gratis hai {{free_sessions}} sessioni, da [[pro]] quante ne vuoi.
- L’export in CSV o testo è incluso da [[pro]].

## Cos’è una sessione?

Una sessione è una cartella, per esempio «Scatola 3», «Vecchio raccoglitore» o «Display #4». Ogni scansione finisce nella **sessione attiva**. Ci sono tre tipi:

| Tipo | A cosa serve | In più |
|---|---|---|
| **Smistamento** | Scatole, raccoglitori, collezioni | Numero e valore per pila |
| **Apertura buste** | Buste, display, tin | Pagato, guadagno, Ø per busta ([altro](../packs/)) |
| **Acquisto** | Valutare e acquistare collezioni | Importo ([altro](../buying/)) [[biz]] |

:::screen sessions "Elenco delle sessioni con filtro per tipo"
- .segs | Filtrare per tipo.
- .ses.active | La **sessione attiva**. È qui che lo scanner conta adesso.
- l:.ses:nth-of-type(4) .v | Le aperture di buste mostrano il guadagno, gli acquisti l’importo.
- c:.newbtn | Creare una **nuova sessione**.
:::

## Creare una nuova sessione

1. In basso su **Sessioni**, poi **Nuova sessione**.
2. Inserisci un nome, per esempio «Scatola 3».
3. Scegli il tipo: smistamento, apertura buste o acquisto.
4. Se vuoi, imposta una **quantità obiettivo**, per esempio il numero stimato di carte nella scatola.

La nuova sessione è subito attiva. Per tornare a una vecchia usa **Continua a scansionare qui**.

## La sessione nel dettaglio

:::screen session "Una sessione con quantità obiettivo e voci"
- .piles3 | Numero e valore per pila.
- c:.ttl .chips | **Carte al minuto**, la tua velocità attuale.
- .goalbar | **Quantità obiettivo** con una previsione del tempo che manca.
- .tag-v | **Varianti:** questo codice esiste in più rarità. Tocca e scegli quella vera.
- .tag-w | **Guarda meglio:** un’altra stampa vale molto di più.
- .tag-g | **Prezzo mancante:** segnata «da verificare» (fisicamente su Singola), controlla a mano. «Da verificare» ha un filtro proprio in alto, con numero e valore.
- .btns2 .p | **Continua a scansionare qui** rende attiva questa sessione e apre lo scanner.
:::

## Modificare le voci

Le carte uguali stanno in una riga, con la quantità (×3).

- **Tocco:** quantità e dettagli, qui scegli anche rarità o variante. Quantità 0 cancella la riga.
- **Pressione lunga:** selezionare più carte, poi cancellarle o **spostarle in un’altra sessione**.
- **Scorrere due volte verso sinistra:** il primo scorrimento chiede, il secondo cancella. Con più carte uguali ne toglie una.

Puoi ordinare per **più recenti**, **più care**, **più economiche**, **nome** o **rarità**.

:::say tip
Scansionato nella sessione sbagliata? Pressione lunga sulla prima carta, tocca le altre, scegli **Sposta in …**.
:::

## Cercare in tutte le sessioni

La **ricerca** nella barra in basso trova le carte per nome o codice del set in tutte le sessioni e mostra dove sono e quanto valgono.

:::screen search "Ricerca in tutte le sessioni"
- .sfield | Digita un nome o un codice del set.
- c:.hits | Risultati, numero di sessioni e valore totale.
- .tag-s | In quale sessione si trova la carta.
:::

## Esportazione per Excel e Google Sheets

[[pro]] In ogni sessione:

- **Esporta CSV:** un file per Excel o Google Sheets con codice del set, nome, rarità, lingua letta, pila, «da verificare», quantità e prezzo.
- **Esporta dettagli prezzi (CSV)** nel menu: per ogni carta i valori Cardmarket (offerta più economica, media a 1, 7 e 30 giorni, trend) e il prezzo USA. Utile per ricalcolare i prezzi da te.
- **Condividi il riepilogo:** un breve testo con numero e valore per pila, per WhatsApp o e-mail.

:::say pro
Ideale per mettere in vendita le carte [[g]] su Cardmarket, Ricardo o nel tuo negozio: in Excel filtra per la colonna «Pila».
:::
