---
title: Scansionare
nav: Scansionare
icon: tempo
mood: excited
mood2: wink
card: Carta sotto, leggi la pila. Scansione continua, strumenti, velocità e trucchi.
desc: Come scansionare con SortUp: scansione continua senza toccare, codice del set e numero Pokémon, luce, zoom, messa a fuoco, digitare un codice, annulla, riscontro con cornice, suono o vibrazione e area di scansione.
lead: Tieni il telefono sopra la carta, io leggo il codice e ti mostro la pila. Niente tocchi, niente pulsante di scatto.
---

**In breve**

- Telefono piatto sopra la carta, codice nel campo luminoso, fatto. Il conteggio avviene da solo.
- Stessa carta di nuovo: toglila un attimo e rimettila, oppure tocca **+1** accanto al risultato.
- Contato male? **Annulla** nella barra degli strumenti.

## Lo scanner in breve

Apri lo scanner con **Scansiona** nella pagina iniziale o con il pulsante rotondo in basso al centro.

:::screen scanner "Scanner con risultato «Singola»"
- .sc-top .pill.grow | **Sessione attiva** e gioco. Tocca il gioco per passare da Yu-Gi-Oh! a Pokémon.
- .sc-top .pill:last-child | **Velocità** in carte al minuto.
- .counts | **Contatori** delle tre pile in questa sessione.
- .visier | **Area di mira.** Il codice deve stare qui. Spostala in su o in giù con il dito.
- c:.tools | **Strumenti:** luce, zoom, blocca la messa a fuoco, ruota lo schermo, digita un codice, annulla.
- .loot .tier | **Risultato:** pila, codice, nome, prezzo e rarità. Il bordo si illumina nel colore della pila.
:::

## Come tenere il telefono

- Tieni il telefono **piatto sopra la carta**, così che riempia bene la cornice. Troppo vicino diventa sfocato.
- Yu-Gi-Oh!: il **codice deve stare nel campo luminoso**, a destra sotto l’immagine.
- Pokémon: metti **tutta la carta nella cornice**. Qualche millimetro che sporge viene letto lo stesso. Il testo delle carte vicine, per esempio in un raccoglitore, viene ignorato.
- Una volta riconosciuta la carta, lo scanner mostra il risultato e la conta. Via la carta, sotto la prossima.

:::say tip "Il mio trucco per le scatole grandi"
Metti il telefono su un treppiede o una pila di libri e fai semplicemente scorrere le carte sotto. Se per te lo schermo è capovolto, tocca una volta **ruota lo schermo**. Con **blocca la messa a fuoco** va ancora più veloce.
:::

## Cosa legge SortUp

### Yu-Gi-Oh!

SortUp legge il **codice del set**. La lingua non conta: `LOB-DE001`, `LOB-IT001` e `LOB-G001` portano alla stessa voce. La **G** è il codice lingua che le primissime stampe tedesche hanno al posto di DE. Funzionano anche i codici senza codice lingua come `LOB001`. Nel CSV la lingua letta compare comunque in una colonna propria.

Le carte scure (Xyz, Link, trappole) SortUp le rilegge una seconda volta con più contrasto e chiaro su scuro se dopo mezzo secondo non ha ancora trovato un codice. Il risultato appare in una barra sottile in basso, così la carta resta visibile.

### Pokémon

SortUp legge il **numero in basso a sinistra**, per esempio `SVI IT 081/198`, o `SV2a 201/165` sulle carte giapponesi (modalità sperimentale, Impostazioni › Giochi). Le carte più vecchie senza codice del set leggibile vengono riconosciute da nome, PS e attacco. Per questo **tutta la carta deve stare nella cornice**.

Se corrispondono più carte e vanno in pile diverse, in basso appare una **scelta** con numero, set e indicazioni come «Full Art» o «Reverse». Se lo scanner legge comunque il numero, sceglie da solo. Con **Verifica dopo** la carta viene segnata «da verificare», con l’opzione più economica come valore provvisorio. Mettila su [[g]]. Se poi lo scanner legge la carta chiaramente, sostituisce la voce finché non togli la carta.

:::say info
**Scansiona Pokémon in 4K** (Impostazioni › Giochi, predefinito: disattivato) legge in modo più nitido i numeri piccoli delle carte vecchie. Consuma più batteria. Se il telefono si scalda o l’anteprima scatta, disattivalo di nuovo.
:::

## La barra degli strumenti

| Strumento | A cosa serve |
|---|---|
| **Luce** | Torcia, con poca luce o carte opache |
| **Zoom** | Ingrandisce l’immagine quando il telefono è più lontano |
| **Blocca la messa a fuoco** | Blocca la nitidezza, ideale con un treppiede. Toccando rimette a fuoco. |
| **Ruota lo schermo** | Gira la vista di 180° quando il telefono sta capovolto sopra la carta |
| **Digita** | Inserire un codice a mano, per esempio per carte graffiate |
| **Annulla** | Annulla l’ultima scansione |

## La stessa carta più volte

Con più carte uguali davanti, togli la carta **un attimo** e metti la successiva. In un raccoglitore, dove l’immagine non è mai del tutto vuota, la stessa carta conta di nuovo appena è rimasta fuori dall’immagine per circa **3 secondi**. Oppure tocca **+1** accanto al risultato. Le quantità si possono cambiare anche dopo nella sessione.

Se tocchi il **risultato stesso**, si aprono le informazioni sulla carta: come nasce il prezzo, altre rarità tra cui scegliere e **Vedi su Cardmarket**. In quel momento non viene contato nulla.

## Riscontro quando una carta viene contata

- **Contata:** il bordo si illumina brevemente nel colore della pila, il contatore in basso scatta.
- **Serve una scelta:** il bordo pulsa di blu.
- **Non riconosciuta:** la cornice della carta diventa grigia e tratteggiata. Metti la carta dritta, avvicinati un po’ o digita il codice.
- **Da verificare:** una cornice grigia significa scelta aperta o prezzo mancante. Metti la carta su [[g]].
- **Guarda meglio:** una cornice dorata significa che un’altra versione potrebbe valere di più.

In **Impostazioni › Scansiona** puoi anche attivare (predefinito: spento):

- **Suono durante la scansione**, utile anche in fiera con le cuffie.
- **Vibrazione per pila:** 1× per [[r]], 2× per [[y]], 3× per [[g]]. Ma la vibrazione muove il telefono proprio mentre viene letta la carta successiva.

## Area di scansione e orientamento

In **Impostazioni › Scansiona**:

- **Area di scansione:** Stretto, Normale o Alto. «Alto» perdona una carta posata male, ma è un po’ più lento. Nello scanner sposti l’area con il dito.
- **Scansiona l’immagine intera:** legge tutta l’immagine della fotocamera invece della sola area di mira (Yu-Gi-Oh!: la banda, Pokémon: la cornice). Più lento, ma utile con carte insolite.
- **Orientamento dello scanner:** se il lato alto del telefono è rivolto verso di te, metti lo scanner **capovolto**. Il modo più rapido è **ruota lo schermo**, in modo permanente qui. **Automatico** lo gira da solo.
- **Avvia direttamente nello scanner:** l’app apre subito la fotocamera.

## Opzioni di velocità

Due interruttori per esperti in **Impostazioni › Scansiona › Velocità** (predefinito: spento):

- **Conferma rapida:** basta una lettura pulita. Più veloce, ma un errore di lettura può contare la carta sbagliata.
- **Riconteggio rapido:** la stessa carta conta di nuovo appena l’immagine è vuota per un attimo. Pratico con molte carte uguali, ma può contare due volte.

:::say warn "Quando il telefono si scalda"
Se il telefono si scalda, lo scanner rallenta un po’. Chiudilo per 2 o 3 minuti, poi riparte a piena velocità.
:::
