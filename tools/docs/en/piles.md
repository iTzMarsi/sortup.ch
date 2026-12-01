---
title: Piles & prices
nav: Piles & prices
icon: kartenfaecher
mood: thinking
mood2: happy
card: Bulk, Lot, Single – how SortUp values cards, rarity tap, currencies and price updates.
desc: How SortUp values trading cards: the Bulk, Lot and Single piles, pile thresholds, the price formula from Cardmarket data, rarity tap, «take a closer look», CHF/EUR/USD and price updates.
lead: Three piles, one rule: only the market price counts. Here I explain where the prices come from, how to adjust the thresholds and what to watch out for with rare prints.
---

## The three piles

| Pile | Colour | Default threshold | What you do with it |
|---|---|---|---|
| [[r]] | Red | below CHF 0.30 | Into the bulk box, only sellable as a big lot |
| [[y]] | Yellow | CHF 0.30 to 0.99 | Sell in a lot or as a playset |
| [[g]] | Green | from CHF 1.00 | List individually or put in the binder |
| [[u]] | Grey | no price known | Goes to bulk, but marked: please check by hand |

The pile depends **only on the market price**, not on rarity. An expensive Secret Rare automatically goes to [[g]] because its price says so. An old Secret Rare with a low resale value goes to [[r]] or [[y]], and that is correct as well.

## Adjust the thresholds

Under **Settings › Pile thresholds** you decide from when a card is red and from when it is green. Everything in between is yellow.

:::screen settings "Settings: pile thresholds, currency and scan options"
- .srow.lim | **Red (bulk) below** this value. Default CHF 0.30.
- .srow.lim2 | **Green (single) from** this value. Default CHF 1.00.
- .srow.cur | **Currency:** CHF, EUR or USD. When you switch, SortUp converts the thresholds.
- .srow.rar | **Ask for rarity:** turn the rarity tap on or off.
- .srow.vib | **Vibration per pile:** buzz 1×, 2× or 3×.
- .srow.area | **Scan area:** narrow, normal or high.
:::

:::say tip
Dealers often set the green threshold higher, for example CHF 2.00, because listing single cards only pays off from there. For your own collection, the default usually fits well.
:::

## Where the prices come from

SortUp values **rather conservatively**. For the question «Bulk, Lot or Single?» that’s more than enough. It’s best to double-check the exact selling price of a green card.

- **Pokémon:** public Cardmarket price list, per print. Price = (average of sales over the last 7 days + cheapest offer) ÷ 2.
- **Yu-Gi-Oh!:** the same formula from the Cardmarket price list, for the cheapest version of the card. Higher rarities under the same set code get the price of their rarity from the YGOPRODeck card data, if that is higher.
- **No price:** if the app finds no price, the card goes to bulk and is marked grey.

You can see the exact source in the app under **Settings › How does the valuation work?**.

## Rarity tap

Some set codes exist in several rarities with very different prices, for example Common, Ultra Rare and Starlight Rare. In that case I briefly ask which one is in front of you.

:::screen rarity "Rarity tap: several rarities under one code"
- .sheet .sh-t | SortUp only asks if the prices are **more than CHF 2.00** apart.
- .sheet .opt.hot | Tap the rarity you’re holding. Its price is what counts.
- .sheet .opt.holo | You can recognise rare versions by embossing, foil and the rarity symbol.
- c:.sheet .skip | **Continue without choosing:** then the cheapest counts. You can correct it later in the session.
:::

For **Pokémon**, continuing without a choice no longer quietly counts the cheapest: the card is marked **check** so you can look at it in the session. More under [Scanning](../scanner/#pokemon-beta).

Without rarity tap, the **cheapest** rarity always counts. That way rare cards never end up on [[g]] by mistake. If you want to be faster and prefer checking the rare cards at the end, switch **Ask for rarity** off and correct in the session: tap the entry, choose the real rarity.

## «Take a closer look»

Sometimes another print of the same card is worth much more than the assigned price: an old set, a 1st Edition or another rarity. SortUp then marks the card with **TAKE A CLOSER LOOK** and shows how much other prints are worth. Check set, edition, rarity and condition.

You set the price spread from which it warns in the settings (default: CHF 10.00).

## Special cases

- **Japanese cards and special prints** are valued correctly as long as they are in the database. Otherwise grey, «price missing».
- **Reverse holo Pokémon** are not recognised separately. The app shows the standard price, while reverse holo versions often have a different market value. Please check by hand.
- **Condition** (near mint, played …) is something the app can’t see. Prices apply to cards in good condition.

## Currency and exchange rates

SortUp calculates in **CHF** (default), **EUR** or **USD**. The rates come from the European Central Bank and are updated about every 6 hours. Offline, the last known rate applies.

## Card data and updates

| Data | Size | Source |
|---|---|---|
| Yu-Gi-Oh! cards, set codes and prices | about 20 MB | YGOPRODeck, Cardmarket price list |
| Pokémon catalogue | included in the app | TCGdex |
| Pokémon prices | downloaded | Cardmarket price list |
| Exchange rates | small | European Central Bank |

You set how often the app checks under **Settings › Card data › Update automatically**:

- **On every start** (default): when you open it, SortUp checks for new prices, at most every 30 minutes, and only downloads if there are any.
- **Daily** or **Weekly:** downloads again once the data is older than 24 hours or 7 days.
- **Manual only:** only when you tap **Update** yourself.

Without internet the last state simply applies, and the app catches up the next time you open it with a connection.

## Revalue

The price is stored **as of the time of the scan**. If you want to see an older session with today’s prices, tap **Revalue (today’s prices)** in the session. Cards that would belong in a different pile today stay where they are and get marked, so you can re-sort them on purpose.
