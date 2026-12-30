---
title: Piles & prices
nav: Piles & prices
icon: kartenfaecher
mood: thinking
mood2: happy
card: Bulk, Lot, Single: how SortUp values cards, rarity tap, currencies and price updates.
desc: How SortUp values trading cards: Bulk, Lot and Single piles, pile thresholds, prices from public Cardmarket data, rarity tap, «Take a closer look», CHF, EUR, USD and price updates.
lead: Three piles, one rule: the market price decides. Here you’ll find where the prices come from, how to adjust the thresholds and what to watch for with rare prints.
---

**At a glance**

- The pile depends only on the market price, not on the rarity.
- SortUp values rather cautiously. Better double-check the exact selling price of a [[g]] card.
- **TAKE A CLOSER LOOK** means: another version of the card could be worth much more.
- **Check** means: the card goes on [[g]], because you go through that pile card by card anyway. It isn’t counted in any pile, though.

## The three piles

| Pile | Default threshold | What you do with it |
|---|---|---|
| [[r]] | below CHF {{red_below}} | Into the bulk box, only sellable as a big lot |
| [[y]] | CHF {{red_below}} to {{lot_to}} | Sell in a lot or as a playset |
| [[g]] | from CHF {{green_from}} | List individually or put in the binder |
| [[u]] | choice open or no known price | Put it on [[g]] and check it there by hand. Own count, not counted in any pile |

An expensive Secret Rare lands on [[g]] because its price says so. An old Secret Rare with a low resale value lands on [[r]] or [[y]], and that is right too.

## Adjust the thresholds

Under **Settings › Pile thresholds** you set from which value a card goes to [[r]] and from which to [[g]]. Everything in between is [[y]]. If you switch currency, SortUp converts the thresholds.

:::screen settings "Settings: pile thresholds, currency and scan options"
- .srow.lim | **Bulk below** this value.
- .srow.lim2 | **Single from** this value.
- .srow.cur | **Currency:** CHF, EUR or USD.
- .srow.rar | **Ask for rarity:** rarity tap on or off.
- .srow.vib | **Vibration per pile.**
- .srow.area | **Scan area:** narrow, normal or high.
:::

:::say tip
Dealers often set the [[g]] threshold higher, for example CHF 2.00, because listing single cards only pays off from there.
:::

## Where the prices come from

SortUp only uses public data. The price is the **average of sales over the last 7 days** on Cardmarket, for a card in good condition. A short price spike doesn’t count: if the week is more than three times the 30-day average, the 30-day average applies. If there are no sales at all, SortUp takes the cheapest offer and adds «Price uncertain».

The scanner shows for example **≈ CHF 0.45 · from 0.03**: first the price used for sorting, then the cheapest offer.

- **Pokémon:** price per print. Reverse Holo and holo-only prints have their own price.
- **Yu-Gi-Oh!:** the public data knows the card, not the print. So the Cardmarket price of the cheapest version only applies to the cheapest print. More expensive prints such as Gold, Starlight or Secret Rare are valued by SortUp from the US price of exactly that print, converted and cautiously reduced. For Starlight, Quarter Century, Grand Master and Extended Art that price is often missing. SortUp then doesn’t guess but marks the card as **check**. If the same code could also be one of these versions, you’ll see a note such as “Could also be Starlight”. You can switch it in the card info.
- **No price:** the card is marked **check** and goes on [[g]].

## Rarity tap

Some set codes exist in several rarities with very different prices. If the prices are more than CHF {{rarity_diff}} apart, I quickly ask which one is in front of you.

:::screen rarity "Rarity tap: several rarities under one code"
- .sheet .sh-t | SortUp only asks when the difference is big enough.
- .sheet .opt.hot | Tap the rarity you’re holding. Its price counts.
- .sheet .opt.holo | You recognise rare versions by embossing, foil and the rarity symbol.
- c:.sheet .skip | **Continue without choosing:** see below.
:::

What happens without a choice:

- **Yu-Gi-Oh!:** the cheapest rarity counts. That way no card lands on [[g]] too expensive by accident. With 4 or more rarities under one code (such as Rarity Collection), SortUp always shows a hint.
- **Pokémon:** the card is marked **check**, provisionally with the cheapest price, and goes on [[g]]. If the scanner then reads it clearly after all, it corrects the entry itself. Otherwise you pick the right one in the session.

Want to be faster? Switch off **Ask for rarity** and correct at the end in the session: tap the entry, choose the real rarity.

## «Take a closer look»

If another print of the same card is worth clearly more, for example an old set, a 1st Edition or another rarity, SortUp marks the card **TAKE A CLOSER LOOK** and shows how much it could be worth. Then check set, edition, rarity and condition. You set the price span for the warning in the settings (default: CHF {{warn_span}}).

## Special cases

- **Japanese cards and special prints** are valued if they are in the card data. Otherwise «Price missing» and **check**.
- **Reverse Holo, 1st Edition and similar variants** can’t be seen by the camera. The standard price counts. If the variant would be worth [[g]], the scanner warns you. In the session you pick the variant by hand.
- **Condition** (Near Mint, Played …) can’t be seen by the app. Prices apply to cards in good condition.

## Currency and exchange rates

SortUp calculates in **CHF** (default), **EUR** or **USD**, with rates from the European Central Bank. Offline, the last known rate applies.

## Card data and updates

| Data | Source |
|---|---|
| Yu-Gi-Oh! cards and set codes | YGOPRODeck |
| Pokémon cards | TCGdex |
| Prices | public Cardmarket data |
| Exchange rates | European Central Bank |

Under **Settings › Card data › Update automatically** you choose when SortUp fetches new prices: **on every start** (default), **daily**, **weekly** or **manual only**. Without internet, the last state applies.

## Revalue

The price **from the time of the scan** is stored. With **Revalue** next to the session’s market value you see an older session at today’s prices. Cards that belong in another pile today stay where they are and get marked. That way you re-sort on purpose.
