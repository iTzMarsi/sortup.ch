---
title: Scansionare
nav: Scansionare
icon: tempo
mood: excited
mood2: wink
card: Carta sotto, leggi la pila. Scansione continua, strumenti, velocità e trucchi.
desc: Come scansionare con SortUp: scansione continua senza toccare, codice del set e numero Pokémon, luce, zoom, messa a fuoco, inserimento manuale, annulla, riscontro con cornice, suono o vibrazione e area di scansione.
lead: Lo scanner è il cuore di SortUp. Tieni il telefono sopra la carta, io leggo il codice e ti mostro la pila. Niente tocchi, niente pulsante di scatto.
---

## Lo scanner in breve

Apri lo scanner con il grande pulsante **Scansiona** nella pagina iniziale o con il pulsante rotondo al centro della barra in basso.

:::screen scanner "Scanner con il risultato «Singola»"
- .sc-top .pill.grow | **Sessione attiva** e gioco. Tocca il gioco per passare da Yu-Gi-Oh! a Pokémon.
- .sc-top .pill:last-child | **Velocità** in carte al minuto, misurata in diretta.
- .counts | **Contatori** delle tre pile in questa sessione: [[r]], [[y]], [[g]].
- .visier | **Area di mira.** Qui deve trovarsi il codice. Trascinala in su o in giù con il dito per spostarla.
- c:.tools | **Strumenti:** luce, zoom, blocca la messa a fuoco, ruota lo schermo, digita il codice, annulla.
- .loot .tier | **Risultato:** pila, codice, nome, prezzo e rarità. Tutto il bordo si illumina del colore della pila.
:::

## Come tenere il telefono

- Tieni il telefono **piatto sopra la carta**, in modo che la carta riempia bene la cornice. Troppo vicino diventa sfocato.
- Il **codice deve stare nella cornice luminosa**. Sulle carte Yu-Gi-Oh! è a destra sotto l’illustrazione (`LOB-IT001`), sulle Pokémon in basso a sinistra (`SVI IT 081/198`).
- Appena il codice è riconosciuto, lo scanner mostra il risultato e conta la carta. Togli la carta, metti la successiva.

:::say tip "Il mio trucco per le scatole grandi"
Metti il telefono su un treppiede, su una pila di libri o sul bordo del tavolo e fai scorrere le carte sotto. Se lo schermo ti risulta capovolto, tocca una volta **Ruota lo schermo**. Niente supporto necessario. Con **Blocca la messa a fuoco** va ancora più veloce.
:::

## Cosa legge SortUp

### Yu-Gi-Oh!

SortUp legge il **codice del set**. La lingua non conta: `LOB-DE001`, `LOB-EN001` e `LOB-IT001` portano alla stessa voce. Funzionano anche i vecchi codici senza sigla della lingua come `LOB001`.

### Pokémon (beta)

Per Pokémon, SortUp legge il **numero in basso a sinistra**, ad esempio `SVI IT 081/198`, o `SV2a 201/165` sulle carte giapponesi. Sulle carte più vecchie senza codice del set leggibile, l’app riconosce la carta da nome, PS e attacco. Per questo **tutta la carta deve stare nella cornice**.

Se più carte corrispondono, SortUp continua a leggere un attimo (numero, attacco). Se vanno tutte sulla stessa pila, la carta viene contata senza chiedere. Altrimenti in basso compare una **scelta** con numero, set, anno e un indizio come «Full Art» o «Reverse». Il fondo della carta resta visibile: se lo scanner legge ancora il numero, risponde da solo alla scelta. **Verifica dopo** segna la carta «da verificare» invece di contare in silenzio la più economica.

:::say info
Per le vecchie carte Pokémon, nelle impostazioni c’è **Scansiona Pokémon in 4K**. Legge i numeri piccoli in modo più nitido, ma consuma più batteria e su alcuni telefoni l’anteprima scatta. Se si scalda o scatta, disattivalo.
:::

## La barra degli strumenti

| Strumento | A cosa serve |
|---|---|
| **Luce** | Accende la torcia. Aiuta con poca luce e con le carte opache. |
| **Zoom** | Ingrandisce l’immagine. Comodo se il telefono è più lontano. |
| **Blocca la messa a fuoco** | Congela la nitidezza, ideale con un treppiede. Un tocco rimette a fuoco. |
| **Ruota lo schermo** | Gira la visualizzazione di 180°. Per telefoni appoggiati al contrario sopra la carta. Vedi [orientamento](#area-di-scansione-e-orientamento). |
| **Digita** | Inserire il codice a mano, ad esempio per carte graffiate. |
| **Annulla** | Annulla l’ultima scansione. |

## La stessa carta più volte

Se sulla pila ci sono più carte uguali, SortUp conta ognuna appena **togli brevemente la carta** e metti la successiva. In alternativa tocca il risultato: **tocca = stessa carta di nuovo (+1)**.

Una scansione sbagliata? Tocca **Annulla**. Nella sessione puoi anche correggere le quantità dopo.

## Riscontro quando una carta viene contata

Non serve guardare il telefono per sapere che una carta è stata contata:

- **Contata:** il bordo si illumina largo nel colore della pila ([[r]], [[y]] o [[g]]) e il contatore in basso salta («+1 · 108»). Il risultato resta finché arriva la carta successiva.
- **Serve una scelta:** il bordo pulsa in blu.
- **Non riconosciuta:** la cornice della carta diventa grigia e tratteggiata. Metti la carta dritta o avvicinati un po’, altrimenti digita il codice.
- **Da verificare:** il giallo vuol dire: guarda bene o verifica dopo.

In **Impostazioni › Scansione** puoi anche attivare (entrambi spenti di default):

- **Suono durante la scansione:** bip breve se contata, doppio bip per una scelta, tono basso se non riconosciuta. Con le cuffie funziona anche in fiera.
- **Vibrazione per pila:** 1× per [[r]], 2× per [[y]], 3× per [[g]]. Attenzione: la vibrazione muove il telefono proprio mentre legge la carta successiva.

## Area di scansione e orientamento

In **Impostazioni › Scansione** adatti lo scanner al tuo tavolo:

- **Area di scansione:** stretta, normale o alta. «Alta» perdona un posizionamento impreciso, ma è un po’ più lenta. Puoi anche spostarla velocemente nello scanner stesso, con il dito.
- **Scansiona l’immagine intera:** legge tutta la carta invece della sola area di mira. Più lento, ma utile per carte insolite.
- **Orientamento dello scanner:** se il telefono è appoggiato con il bordo superiore verso di te, metti lo scanner **capovolto** per leggerlo dal tuo posto. Il modo più veloce è il pulsante **Ruota lo schermo** nella barra degli strumenti, in modo permanente nelle impostazioni. Con **Automatico** si gira da solo appena il testo della carta è capovolto dal punto di vista del telefono.
- **Avvia direttamente nello scanner:** l’app apre subito la fotocamera invece della pagina iniziale. Ideale per grandi quantità.

## Opzioni di velocità

Per i più esperti ci sono due interruttori in **Impostazioni › Scansione › Velocità** (predefinito: spenti):

- **Conferma rapida:** basta una lettura pulita invece di due uguali. Risparmia circa un fotogramma per carta. Rischio: un solo errore di lettura conta la carta sbagliata.
- **Riconteggio rapido:** la stessa carta conta di nuovo appena l’immagine è brevemente vuota. Utile con pile di carte uguali. Rischio: doppio conteggio se la carta resta ferma e diventa brevemente sfocata.

:::say warn "Se il telefono si scalda"
La scansione continua impegna la fotocamera. Se il telefono si scalda, lo scanner risparmia energia e rallenta un po’. Chiudilo per 2 o 3 minuti, poi riparte a piena velocità.
:::
